"""Behaviour tests for bin/mw. Every test uses a throwaway MW_HOME, never the real products/."""
import contextlib
import datetime
import fcntl
import hashlib
import importlib.machinery
import importlib.util
import io
import json
import os
import pty
import re
import select
import shlex
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
MW = ROOT / "bin" / "mw"


def load_mw():
    loader = importlib.machinery.SourceFileLoader("mw_cli", str(MW))
    spec = importlib.util.spec_from_loader("mw_cli", loader)
    module = importlib.util.module_from_spec(spec)
    before, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = before
    return module


mw = load_mw()
BET = {
    "hypothesis": "Maintainers star repos whose README shows output, so a new README brings trials",
    "audience": "solo maintainers of Python CLIs",
    "channel": "GitHub README",
    "metric": "people who finish one real run",
    "metric_type": "count",
    "success_event": "first run that exits 0",
    "eligible": "people who install after the change",
    "window": "7 days from install",
    "source": "run log, daily summary",
    "higher_is_better": "yes",
    "baseline": "3", "target": "20", "floor": "8", "min_sample": "40",
    "sample_why": "about what one week brings",
    "measure_on": "2027-01-31",
    "made_by": "Claude session A",
}
RATE = {"metric_type": "rate", "baseline": "0.1", "target": "0.3", "floor": "0.15"}
LIVE = ("--live-matches", "yes")
PROOF = """# Proof

| id | claim | evidence | source | checked on | status |
|---|---|---|---|---|---|
| P1 | Runs in one command | ran it on a clean machine | README, tests/test_run.py | 2027-01-09 | ship |
| P2 | Works offline | no network calls in src | src/net.py | 2027-01-09 | ship |
| P3 | Loved by teams | none | none | 2027-01-09 | needs-proof |
"""
WEAKEST = "The opening line says nothing a rival could not say"
REVIEW = """# Review

| claim | where | proof |
|---|---|---|
| "Run it once" | readme.md | [P1] |
| "No network needed" | readme.md | [P2] |

Checked at source: P1, ran the command myself.

Verdict: pass
"""


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        env = mock.patch.dict(os.environ, {"MW_HOME": str(self.home)})
        env.start()
        self.addCleanup(env.stop)
        self.today("2027-01-10")

    def today(self, day):
        moment = datetime.datetime.fromisoformat(day + "T12:00:00+00:00")
        patch = mock.patch.object(mw, "now", lambda: moment)
        patch.start()
        self.addCleanup(patch.stop)

    def run_mw(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = mw.main([str(a) for a in args])
        return code, out.getvalue(), err.getvalue()

    def ok(self, *args):
        code, out, err = self.run_mw(*args)
        self.assertEqual(code, 0, f"mw {args} failed: {err}")
        return out

    def refused(self, code, *args):
        got, out, err = self.run_mw(*args)
        self.assertEqual(got, 1, f"expected refusal {code}, but mw {args} exited {got}: {out}")
        self.assertRegex(err, rf"^error: {code}: \S", f"wrong refusal for mw {args}")
        return err

    # One step at a time, each leaving cycle 1 of "foo" in the named state.
    def cdir(self, n=1, slug="foo"):
        return next((self.home / "products" / slug / "cycles").glob(f"{n:03d}-*"))

    def write_bet(self, n=1, slug="foo", **changes):
        fields = {**BET, **changes}
        body = "".join(f"{k}: {v}\n" for k, v in fields.items() if v is not None)
        (self.cdir(n, slug) / "bet.md").write_text(f"---\n{body}---\n\n# Bet\n", encoding="utf-8")

    def setup_product(self):
        if not (self.home / "products/foo").exists():
            self.ok("init", "foo", "--name", "Foo")
            self.proof = self.home / "products/foo/proof.md"
            self.proof.write_text(PROOF)

    def drafted(self, n=1, **changes):
        self.setup_product()
        self.ok("cycle", "foo", f"Show the output {n}")
        self.write_bet(n, **changes)

    def locked(self, n=1, **changes):
        self.drafted(n, **changes)
        self.ok("lock", "foo", n)

    def made(self, n=1, **changes):
        self.locked(n, **changes)
        (self.cdir(n) / "assets" / "readme.md").write_text("Run it once. See the output.\n")
        (self.cdir(n) / "review.md").write_text(REVIEW)

    def passed(self, n=1, **changes):
        self.made(n, **changes)
        self.ok("review", "foo", n, "--verdict", "pass", "--reviewer", "Codex session B")

    def approve(self, n=1, typed=None, weakest=WEAKEST, before_typing=lambda: None, before_answering=lambda: None):
        """Approve as the owner would, with the terminal faked. RealTerminal uses a real one."""
        out, err = io.StringIO(), io.StringIO()
        self.prompts = []  # (prompt, everything on the screen when it was asked)

        def owner(prompt):
            self.prompts.append((prompt, out.getvalue()))
            if "Enter for more" in prompt:
                return ""
            if "weakest" in prompt:
                before_answering()
                return weakest
            code = " ".join(out.getvalue().split()).rpartition("revision code: ")[2]  # a narrow screen wraps it
            before_typing()
            return code if typed is None else typed

        with mock.patch.object(mw, "is_terminal", lambda: True), mock.patch.object(mw, "ask", owner), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = mw.main(["approve", "foo", str(n)])
        return code, out.getvalue(), err.getvalue()

    def approve_refused(self, code, n=1, **how):
        got, out, err = self.approve(n, **how)
        self.assertEqual(got, 1, f"expected refusal {code}: {out}")
        self.assertRegex(err, rf"^error: {code}: \S")
        return err

    def approved(self, n=1, **changes):
        self.passed(n, **changes)
        code, _, err = self.approve(n)
        self.assertEqual(code, 0, err)

    def shipped(self, n=1, **changes):
        self.approved(n, **changes)
        self.ok("ship", "foo", n, "--url", "https://example.com/foo")

    def measured(self, value="25", n=1, **changes):
        self.shipped(n, **changes)
        self.today(changes.get("measure_on", BET["measure_on"]))
        self.ok("result", "foo", n, "--value", value, "--sample", "50", *LIVE)

    def closed(self, n=1):
        self.measured(n=n)
        self.ok("learn", "foo", n, "Showing output first brought more real runs", "--next", "Try the same on the docs page")

    def state(self, n=1):
        return json.loads((self.cdir(n) / "state.json").read_text())

    def events(self, n=1):
        return [json.loads(line) for line in (self.cdir(n) / "events.jsonl").read_text().splitlines()]

    def result(self, value, sample="50", *more, n=1):
        return self.ok("result", "foo", n, "--value", value, "--sample", sample, *LIVE, *more)


class SetupAndPaths(Case):
    def test_init_creates_product_files_from_templates(self):
        self.ok("init", "foo", "--name", "Foo & Co")
        product = self.home / "products/foo"
        self.assertIn("Foo & Co", (product / "brief.md").read_text())
        self.assertIn("| id | claim | evidence | source | checked on | status |", (product / "proof.md").read_text())
        self.assertTrue((product / "learnings.md").exists())
        self.assertTrue((product / "research").is_dir())
        self.assertNotIn("{{", "".join(p.read_text() for p in product.glob("*.md")))

    def test_bad_slugs_and_path_escape_are_refused(self):
        for slug in ("../evil", "..", ".", str(self.home / "evil"), "foo/bar", "Foo", "", "-foo", "foo\n", "fo o", "a" * 42, "é"):
            with self.subTest(slug=slug):
                self.refused("bad_slug" if not slug.startswith("-") else "usage", "init", slug, "--name", "X")
        self.assertEqual([p.name for p in self.home.iterdir() if p.name != "products"], [])
        for command in (["status"], ["check"]):
            self.refused("bad_slug", *command, "../..")

    def test_longest_slug_is_allowed(self):
        self.ok("init", "a" * 41, "--name", "X")

    def test_init_twice_does_not_overwrite(self):
        self.ok("init", "foo", "--name", "Foo")
        (self.home / "products/foo/brief.md").write_text("owner's facts")
        self.refused("product_exists", "init", "foo", "--name", "Again")
        self.assertEqual((self.home / "products/foo/brief.md").read_text(), "owner's facts")

    def test_a_failed_creation_leaves_nothing_and_can_be_retried(self):
        def fail_write(name):
            real = mw.write_text
            return mock.patch.object(mw, "write_text", lambda path, text: real(path, text) if path.name != name
                                     else (_ for _ in ()).throw(OSError("disk full")))

        def no_template():
            return mock.patch.object(mw, "template", side_effect=FileNotFoundError(2, "No such file", "x.md"))

        cycles = self.home / "products/foo/cycles"
        for command, broken, made in (
            (("init", "foo", "--name", "Foo"), (no_template, lambda: fail_write("proof.md")), self.home / "products/foo"),
            (("cycle", "foo", "Idea"), (no_template, lambda: fail_write("bet.md"), lambda: fail_write("events.jsonl")),
             cycles / "001-idea"),
        ):
            for i, failure in enumerate(broken):
                with self.subTest(command=command[0], failure=i):
                    with failure():
                        self.refused("io", *command)
                    self.assertFalse(made.exists())
                    self.assertFalse((self.home / "products/.staging.tmp").exists())
                    self.ok("status")
                    self.ok("check")
            self.ok(*command)
            self.assertTrue(made.is_dir())
        self.assertEqual([p.name for p in cycles.iterdir()], ["001-idea"])
        self.ok("check")

    def test_symlinked_product_is_refused(self):
        outside = self.home / "outside"
        (outside / "cycles").mkdir(parents=True)
        (self.home / "products").mkdir()
        (self.home / "products/foo").symlink_to(outside)
        self.refused("symlink", "cycle", "foo", "Escape")
        self.assertEqual(list((outside / "cycles").iterdir()), [])

    def test_unknown_product_and_cycle(self):
        self.refused("no_product", "cycle", "nope", "T")
        self.ok("init", "foo", "--name", "Foo")
        self.refused("no_cycle", "lock", "foo", "1")
        self.refused("bad_cycle", "lock", "foo", "../1")

    def test_title_cannot_escape_the_cycles_folder(self):
        self.ok("init", "foo", "--name", "Foo")
        self.ok("cycle", "foo", "../../Big: Launch!")
        self.assertEqual(self.cdir().name, "001-big-launch")
        self.refused("bad_text", "cycle", "foo", "../..")
        self.refused("bad_title", "cycle", "foo", "日本語")
        self.refused("bad_text", "cycle", "foo", "two\nlines")

    def test_drafts_and_locked_cycles_are_capped_separately(self):
        for n in (1, 2, 3):
            self.drafted(n)
        self.refused("too_many_drafts", "cycle", "foo", "Fourth")
        for n in (1, 2, 3):
            self.ok("lock", "foo", n)
        self.drafted(4)
        self.refused("too_many_open", "lock", "foo", "4")
        self.assertEqual(self.state(4)["status"], "draft")
        self.ok("abandon", "foo", "2", "--why", "audience was wrong")
        self.ok("lock", "foo", "4")

    def test_a_shipped_or_measured_cycle_still_counts_as_open(self):
        self.shipped(1)
        self.measured(n=2)
        self.today("2027-01-10")
        self.locked(3)
        self.drafted(4)
        self.refused("too_many_open", "lock", "foo", "4")
        self.ok("learn", "foo", "2", "Done", "--next", "Lock the next one")
        self.ok("lock", "foo", "4")

    def test_usage_errors_use_the_same_format(self):
        for args in (["nonsense"], ["init", "foo"], [], ["ship"]):
            with self.subTest(args=args):
                self.refused("usage", *args)


class Lock(Case):
    def test_untouched_template_cannot_be_locked(self):
        self.ok("init", "foo", "--name", "Foo")
        self.ok("cycle", "foo", "T")
        message = self.refused("bet_incomplete", "lock", "foo", "1")
        for field in BET:
            self.assertIn(field, message)

    def test_each_field_is_required(self):
        self.drafted()
        for field in BET:
            for value in (None, "", "TBD", "tbd (ask owner)", "<number>", "...", "?", "todo", "''"):
                with self.subTest(field=field, value=value):
                    self.write_bet(**{field: value})
                    self.assertIn(field, self.refused("bet_incomplete", "lock", "foo", "1"))

    def test_numbers_must_be_plain_numbers(self):
        self.drafted()
        for field in ("baseline", "target", "floor", "min_sample"):
            for value in ("lots", "nan", "inf", "-inf", "-3", "1e3", "12%", "1,200", "1_000", "١٢", "0x10"):
                with self.subTest(field=field, value=value):
                    self.write_bet(**{field: value})
                    self.refused("bet_not_a_number", "lock", "foo", "1")

    def test_floor_above_target(self):
        self.drafted(floor="21")
        self.refused("bet_floor_above_target", "lock", "foo", "1")
        self.write_bet(floor="20")
        self.ok("lock", "foo", "1")

    def test_min_sample_is_a_whole_number_of_at_least_one(self):
        self.drafted()
        for value in ("0", "2.5"):
            with self.subTest(value=value):
                self.write_bet(min_sample=value)
                self.refused("bet_bad_sample", "lock", "foo", "1")

    def test_measure_date_is_real_and_not_already_past(self):
        self.drafted()
        for value in ("soon", "31-01-2027", "2027-02-30", "20270131"):
            with self.subTest(value=value):
                self.write_bet(measure_on=value)
                self.refused("bad_date", "lock", "foo", "1")
        self.write_bet(measure_on="2027-01-09")
        self.refused("measure_date_past", "lock", "foo", "1")
        self.write_bet(measure_on="2027-01-10")
        self.ok("lock", "foo", "1")

    def test_same_field_twice_is_refused(self):
        self.drafted()
        bet = self.cdir() / "bet.md"
        bet.write_text(bet.read_text().replace("target: 20\n", "target: 20\ntarget: 5\n"))
        self.refused("bet_duplicate_field", "lock", "foo", "1")

    def test_bet_without_fences_or_with_stray_lines(self):
        self.drafted()
        bet = self.cdir() / "bet.md"
        bet.write_text("target: 20\n")
        self.refused("bet_unreadable", "lock", "foo", "1")
        self.write_bet(audience="solo maintainers\nand their friends")
        self.refused("bet_unreadable", "lock", "foo", "1")
        bet.write_bytes(b"---\n\xff\xfe\n---\n")
        self.refused("not_text", "lock", "foo", "1")
        bet.unlink()
        self.refused("missing_file", "lock", "foo", "1")

    def test_metric_type_and_direction(self):
        self.drafted()
        for value in ("ratio", "Count of runs"):
            self.write_bet(metric_type=value)
            self.refused("bet_bad_metric_type", "lock", "foo", "1")
        for value in ("no", "lower", "yes and no"):
            self.write_bet(higher_is_better=value)
            self.refused("bet_lower_is_better", "lock", "foo", "1")

    def test_rate_numbers_are_fractions(self):
        self.drafted()
        for field in ("baseline", "target"):
            with self.subTest(field=field):
                self.write_bet(**{**RATE, field: "30"})
                self.refused("bet_bad_rate", "lock", "foo", "1")
        self.write_bet(**RATE)
        self.ok("lock", "foo", "1")

    def test_control_characters_cannot_reach_the_approval_screen(self):
        self.drafted(audience="maintainers\x1b[2Jtarget 1")
        self.refused("bad_text", "lock", "foo", "1")

    def test_second_lock_is_refused(self):
        self.locked()
        self.write_bet(target="10")
        self.refused("already_locked", "lock", "foo", "1")

    def test_bet_edited_after_lock_blocks_every_later_step(self):
        steps = {
            "made": ("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B"),
            "approved": ("ship", "foo", "1", "--where", "HN"),
            "shipped": ("result", "foo", "1", "--value", "15", "--sample", "50", *LIVE),
            "measured": ("learn", "foo", "1", "We learned a thing", "--next", "x"),
        }
        self.passed(1)
        self.write_bet(1, target="10")
        self.approve_refused("bet_changed", 1)
        self.ok("abandon", "foo", "1", "--why", "test")
        for n, (state, command) in enumerate(steps.items(), 2):
            with self.subTest(state=state):
                self.today("2027-01-10")
                getattr(self, state)(n=n)
                self.write_bet(n, target="10")
                command = command[:2] + (str(n),) + command[3:]
                self.refused("bet_changed", *command)
                self.write_bet(n)
                self.ok("abandon", "foo", n, "--why", "test") if state != "measured" else self.ok(*command)


class Review(Case):
    def test_review_needs_a_locked_bet(self):
        self.drafted()
        self.refused("not_locked", "review", "foo", "1", "--verdict", "fix", "--reviewer", "Codex B")

    def test_pass_needs_review_md(self):
        self.made()
        review = self.cdir() / "review.md"
        for text in (None, "  \n"):
            review.unlink() if text is None else review.write_text(text)
            self.refused("no_review", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")

    def test_pass_cannot_contradict_the_written_review(self):
        self.made()
        for line in ("Verdict: fix", "**Verdict:** do not ship", "## Verdict: <pass, fix or do not ship>",
                     "Verdict: pass\n\nVerdict: fix"):
            with self.subTest(line=line):
                (self.cdir() / "review.md").write_text(f"# Review\n\n{line}\n")
                self.refused("review_disagrees", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")

    def test_pass_needs_at_least_one_asset(self):
        self.made()
        (self.cdir() / "assets/readme.md").unlink()
        (self.cdir() / "assets/.DS_Store").write_text("")
        self.refused("no_assets", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")

    def test_verdict_and_reviewer_are_checked(self):
        self.made()
        self.refused("usage", "review", "foo", "1", "--verdict", "ok", "--reviewer", "Codex B")
        self.refused("bad_text", "review", "foo", "1", "--verdict", "pass", "--reviewer", " ")

    def test_fix_returns_to_making_even_after_approval(self):
        self.approved()
        self.ok("review", "foo", "1", "--verdict", "fix", "--reviewer", "Codex B")
        self.assertEqual(self.state()["status"], "making")
        self.refused("not_approved", "ship", "foo", "1", "--where", "HN")
        self.approve_refused("not_reviewed")

    def test_reviewer_must_not_be_the_writer(self):
        self.made()
        for name in ("Claude session A", "claude  SESSION a", "Claude-session-A."):
            for verdict in ("pass", "fix"):
                with self.subTest(name=name, verdict=verdict):
                    self.refused("reviewer_is_writer", "review", "foo", "1", "--verdict", verdict, "--reviewer", name)
        self.refused("reviewer_is_subagent", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Claude subagent 2")

    PASS = ("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")

    def test_pass_needs_a_claims_table_or_the_exact_line(self):
        self.made()
        review = self.cdir() / "review.md"
        other_table = "| dimension | score |\n|---|---|\n| clarity | 5 [P1] |\n"
        empty_table = "| claim | where | proof |\n|---|---|---|\n"
        for body in ("Looks fine to me.", "no factual claims", "There are No factual claims. Honest.",
                     "- claim one [P1]", other_table, empty_table):
            with self.subTest(body=body):
                review.write_text(f"{body}\n\nVerdict: pass\n")
                self.refused("no_claims_table", *self.PASS)
        review.write_text(REVIEW.replace("[P2]", "obvious"))
        self.assertIn("No network needed", self.refused("claim_without_proof", *self.PASS))
        review.write_text("No factual claims.\n\nVerdict: pass\n")
        self.ok(*self.PASS)
        self.ok("review", "foo", "1", "--verdict", "fix", "--reviewer", "Codex B")  # fix has no such rule

    def test_pass_is_refused_while_an_asset_has_an_open_marker(self):
        self.made()
        assets = self.cdir() / "assets"
        (assets / "logo.png").write_bytes(b"\x89PNG\xff\xfe[NEED")  # not text, so not a marker
        (assets / "pages").mkdir()
        page = assets / "pages/home.html"
        for marker in ("[NEED: install time, from a clean run]", "[need a quote]"):
            with self.subTest(marker=marker):
                page.write_text(f"<p>Fast. {marker}</p>")
                self.assertIn("pages/home.html", self.refused("open_marker", *self.PASS))
        self.ok("review", "foo", "1", "--verdict", "fix", "--reviewer", "Codex B")
        page.write_text("<p>You need Python.</p>")
        self.ok(*self.PASS)

    def test_pass_binds_only_real_shippable_proof(self):
        self.made()
        review = self.cdir() / "review.md"
        for cite, code in (("[P3]", "proof_not_ship"), ("[P9]", "proof_missing"), ("[P1, P3]", "proof_not_ship")):
            with self.subTest(cite=cite):
                review.write_text(REVIEW.replace("[P1]", cite))
                self.refused(code, *self.PASS)
        review.write_text(REVIEW)
        self.proof.write_text(PROOF.replace("| README, tests/test_run.py |", "| TBD |"))
        self.refused("proof_incomplete", *self.PASS)
        self.proof.write_text(PROOF + PROOF.splitlines()[4] + "\n")
        self.refused("proof_duplicate_id", *self.PASS)
        self.proof.write_text(PROOF)
        self.ok(*self.PASS)
        self.assertEqual(sorted(self.events()[-1]["proof"]), ["P1", "P2"])

    def test_symlinked_assets_are_refused(self):
        self.made()
        secret = self.home / "secret.txt"
        secret.write_text("x")
        assets = self.cdir() / "assets"
        for target in (secret, self.home):
            (assets / "link").symlink_to(target)
            self.refused("symlink", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
            (assets / "link").unlink()
        (assets / "readme.md").unlink()
        assets.rmdir()
        assets.symlink_to(self.home)
        self.refused("symlink", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")


class ApproveAndShip(Case):
    def change(self, how, n):
        assets = self.cdir(n) / "assets"
        if how == "changed":
            (assets / "readme.md").write_text("Loved by 10,000 teams.\n")
        elif how == "added":
            (assets / "extra").mkdir()
            (assets / "extra/post.md").write_text("new\n")
        elif how == "removed":
            (assets / "readme.md").unlink()
        else:
            (assets / "readme.md").rename(assets / "other.md")

    def test_approve_needs_a_pass(self):
        self.made()
        self.approve_refused("not_reviewed")

    def test_approve_refuses_without_a_terminal(self):
        self.passed()
        self.refused("not_a_terminal", "approve", "foo", "1")
        self.assertEqual(self.state()["status"], "passed")

    def test_there_is_no_flag_to_skip_the_code(self):
        self.passed()
        for extra in (["--quote", "go"], ["--by", "Owner"], ["--yes"], ["--code", "x"], ["--force"], ["x"]):
            with self.subTest(extra=extra):
                self.refused("usage", "approve", "foo", "1", *extra)

    def test_wrong_code_approves_nothing(self):
        self.passed()
        for typed in ("", "yes", "looks great", "00000000"):
            with self.subTest(typed=typed):
                self.approve_refused("wrong_code", typed=typed)
        self.assertEqual(self.state()["status"], "passed")

    def test_judgement_line_is_required_and_recorded_only_with_the_code(self):
        self.passed()
        before = {p: p.read_bytes() for p in (self.cdir() / "events.jsonl", self.cdir() / "state.json")}
        for weakest in ("", "  ", "...", "TBD", "a\x1b[2Jb", "x" * 1001):
            with self.subTest(weakest=weakest[:9]):
                self.assertIn("nothing was approved", self.approve_refused("bad_text", weakest=weakest))
                self.assertNotIn("revision code", self.prompts[-1][1])
        for typed in ("", "no"):
            self.approve_refused("wrong_code", typed=typed)
        self.assertEqual({p: p.read_bytes() for p in before}, before)
        self.assertFalse([p for p in self.home.rglob("*") if p.is_file() and WEAKEST.encode() in p.read_bytes()])
        code, out, err = self.approve(weakest=f"  {WEAKEST} ")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.events()[-1]["weakest"], WEAKEST)
        self.assertIn(WEAKEST, out.split("revision code: ")[1])
        self.ok("check")

    def test_judgement_line_stays_private(self):
        self.approved()
        self.assertNotIn(WEAKEST, self.ok("packet", "foo", "1") + self.ok("status"))
        self.ok("ship", "foo", "1", "--where", "HN")
        self.today("2027-01-31")
        self.result("25")
        self.ok("learn", "foo", "1", "Lesson", "--next", "x")
        found = {p.name for p in self.home.rglob("*") if p.is_file() and WEAKEST.encode() in p.read_bytes()}
        self.assertEqual(found, {"events.jsonl", "state.json"})

    # Lines from files start with | or, when they continue the line above, with : (see mw.quoted).
    def unquoted(self, screen):
        """The text the owner was shown from files, with mw's own lines and the wrapping removed."""
        text = "\n".join(line for line in screen.splitlines() if line[:2] in ("| ", ": "))
        return re.sub(r"(?m)^\| ", "", text.replace("\n: ", ""))

    def test_screen_order_and_nothing_of_the_review_before_the_judgement(self):
        self.passed()
        code, screen, err = self.approve()
        self.assertEqual(code, 0, err)
        (_, first), = [p for p in self.prompts if p[0].startswith("Before you see the review: what is the weakest part")]
        self.assertIn("Run it once. See the output.", first)
        for hidden in ("Verdict", "Checked at source", "Codex session B", "ran it on a clean machine", "revision code",
                       BET["target"], BET["metric"], self.state()["approval"]["revision"][:mw.CODE]):
            self.assertNotIn(hidden, first)
        shown = self.unquoted(screen)
        order = ["Show the output 1", "readme.md", "Run it once. See the output.",
                 "Runs in one command", "ran it on a clean machine", "README, tests/test_run.py", "Works offline",
                 BET["hypothesis"], BET["metric"], "target 20", BET["sample_why"], BET["made_by"], "Codex session B",
                 REVIEW.strip()]
        places = [shown.index(part) for part in order]
        self.assertEqual(places, sorted(places))
        prompt, last = self.prompts[-1]
        self.assertIn("Type the code", prompt)
        self.assertRegex(last.splitlines()[-1], r"^revision code: [0-9a-f]{8,}$")

    def test_numbers_are_shown_with_their_type_and_unit(self):
        for n, bet, expected in (
            (1, {"baseline": "0", "target": "1", "floor": "0.5"}, "count, target 1, floor 0.5, baseline 0, "),
            (2, {"metric_type": "rate", "baseline": "0", "target": "1", "floor": "0.5"},
             "rate, target 1 (100%), floor 0.5 (50%), baseline 0 (0%), "),
            (3, {"metric_type": "rate", "baseline": "0.0010", "target": "0.125", "floor": "0.1"},
             "rate, target 0.125 (12.5%), floor 0.1 (10%), baseline 0.0010 (0.1%), "),
        ):
            with self.subTest(expected=expected):
                self.passed(n, **bet)
                self.assertIn("numbers: " + expected, self.unquoted(self.approve(n)[1]))

    def test_all_text_is_shown_however_long(self):
        self.locked()
        assets = self.cdir() / "assets"
        long = "".join(f"line {i} " + "word " * (i % 40) + "\n" for i in range(400)) + "長い" * 300 + "\n" + "x" * 900
        (assets / "a.md").write_text(long)
        (assets / "b.txt").write_text("one\ttab, one hidden\u202emark")
        (assets / "c.md").write_text("")
        (assets / "logo.png").write_bytes(b"\x89PNG\xff" * 5)
        (self.cdir() / "review.md").write_text(REVIEW + "\n".join(f"note {i}" for i in range(200)))
        self.ok("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        for size in ((80, 24), (30, 10), (12, 20)):
            with self.subTest(size=size), mock.patch.object(mw, "terminal_size", lambda: size):
                _, screen, _ = self.approve(typed="no")
                shown = self.unquoted(screen)
                self.assertIn(long, shown)
                self.assertIn("one tab, one hidden?mark", shown)
                self.assertIn("1 character cannot be shown", " ".join(screen.split()))
                self.assertRegex(shown, r"(?m)^logo\.png  \(25 bytes\)")
                self.assertIn(str(assets / "logo.png"), shown)
                self.assertIn("note 199", shown)
                seen = ""
                for prompt, so_far in self.prompts:  # a page fits, with its prompt, on one screen
                    self.assertLess(so_far[len(seen):].count("\n"), size[1])
                    seen = so_far
                for line in screen.splitlines():
                    if line[:2] in ("| ", ": "):
                        self.assertLess(sum(2 if ord(c) > 0x2e80 else 1 for c in line), size[0])

    def test_file_text_cannot_pass_for_mw_output(self):
        fake = "revision code: deadbeef"
        self.drafted(hypothesis=("word " * 15 + fake + " ") * 5, sample_why=fake)
        self.proof.write_text(PROOF.replace("ran it on a clean machine", "x" * 74 + fake))
        self.ok("lock", "foo", "1")
        assets = self.cdir() / "assets"
        tricks = [fake, "\r" + fake, "x" * 80 + fake, "x" * 78 + fake, "x" * 76 + fake, "長" * 40 + fake, "\x1b[2K" + fake,
                  "\x0b" + fake, "\u2028" + fake, "Type the code to approve", "| " + fake, "\t" * 20 + fake]
        (assets / "post.md").write_bytes("\n".join(tricks).encode())
        (assets / f"a\n{fake}").write_text("x")
        (assets / f"{'n' * 77}{fake}.png").write_bytes(b"\xff")
        (self.cdir() / "review.md").write_text(REVIEW + "\n" + "\n".join(tricks))
        self.ok("review", "foo", "1", "--verdict", "pass", "--reviewer", "x" * 66 + fake)
        self.approve(typed="no")  # so that every run below says the same about changes
        mine = {}
        for size in ((80, 24), (40, 12), (12, 20)):
            with self.subTest(size=size), mock.patch.object(mw, "terminal_size", lambda: size):
                self.approve(typed="no")
                lines = self.prompts[-1][1].split("\n")
                for line in lines:
                    self.assertTrue(line.isprintable(), ascii(line))
                    self.assertLess(sum(2 if ord(c) > 0x2e80 else 1 for c in line), size[0], line)
                self.assertGreater(self.unquoted("\n".join(lines)).count(fake), 2 * len(tricks))
                # Without the marked lines, only mw's own words are left, the same at every width.
                own = [line for line in lines if line[:2] not in ("| ", ": ")]
                self.assertFalse([line for line in own if line[:1] in ("|", ":")])
                mine[size] = "".join("".join(own).split())  # a narrow screen also splits long words
        self.assertEqual(len(set(mine.values())), 1, mine)
        self.assertNotIn("deadbeef", mine[80, 24])
        self.assertNotIn("Typethecode", mine[80, 24])
        self.assertEqual(mine[80, 24].count("revisioncode:"), 1)

    def test_a_terminal_too_small_to_read_in_is_refused(self):
        self.passed()
        for size in ((1, 1), (11, 50), (40, 5), (12, 11)):
            with self.subTest(size=size), mock.patch.object(mw, "terminal_size", lambda: size):
                self.approve_refused("terminal_too_small")
                self.assertEqual(self.prompts, [])

    def passed_again(self, change):
        change(self.cdir() / "assets")
        self.ok("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")

    def changes(self, **how):
        """The part of the asset screen about earlier text, always before the judgement line."""
        self.approve(**how)
        first = next(shown for prompt, shown in self.prompts if "weakest" in prompt)
        return first[first.index("\nCHANGES"):]

    def test_screen_shows_what_changed_since_the_owner_last_saw_it(self):
        self.passed()
        readme = "readme.md"
        self.assertIn("first text you have been shown", self.changes(typed="no", weakest=""))
        self.assertIn("none since the text you were last shown", self.changes(typed="no"))
        self.passed_again(lambda a: None)
        self.assertIn("none since the text you were last shown", self.changes())

        self.passed_again(lambda a: (a / readme).write_text("Run it twice. See the output.\n"))
        after_approval = self.changes(typed="no")
        self.assertIn("since the text you approved", after_approval)
        self.assertRegex(after_approval, r"(?m)^\| -Run it once\. See the output\.\n\| \+Run it twice\. See the output\.$")
        self.assertEqual(self.changes(typed="no"), after_approval)  # asking again hides nothing

        def rework(a):
            (a / readme).unlink()
            (a / "new.md").write_text("New.\n")
            (a / "logo.png").write_bytes(b"\xff1")
        self.passed_again(rework)
        after_showing = self.changes(typed="no")
        self.assertIn("since the text you were shown", after_showing)
        for part in ("Removed:\n| readme.md\n", "| -Run it twice. See the output.", "Added:\n| new.md\n", "Added:\n| logo.png\n"):
            self.assertIn(part, after_showing)

        def small(a):
            (a / "new.md").write_bytes(b"New.\r\n")
            (a / "logo.png").write_bytes(b"\xff2")
        self.passed_again(small)
        last = self.changes(typed="no")
        self.assertRegex(last, r"Changed:\n\| new\.md\n.*line endings")
        self.assertRegex(last, r"Changed:\n\| logo\.png\n.*not text")
        self.ok("check")

    def test_a_revision_never_shown_is_not_called_seen(self):
        self.passed()
        self.passed_again(lambda a: (a / "readme.md").write_text("Second\n"))
        self.assertIn("first text you have been shown", self.changes(typed="no"))

    def test_altered_earlier_copy_is_caught_and_not_compared(self):
        self.approved()
        copy, = (self.cdir() / "seen").glob("*/readme.md")
        good = copy.read_text()
        copy.write_text("Run it twice.\n")
        self.passed_again(lambda a: (a / "readme.md").write_text("Run it twice.\n"))
        self.assertRegex(self.changes(typed="no"), r"no earlier text to compare with\n.*was altered")
        code, out, _ = self.run_mw("check")
        self.assertEqual(code, 1)
        self.assertIn("seen_changed", out)
        copy.unlink()
        self.assertIn("seen_changed", self.run_mw("check")[1])
        copy.parent.rmdir()
        self.assertIn("seen_changed", self.run_mw("check")[1])  # approved, so a copy must exist
        copy.parent.mkdir()
        copy.write_text(good)
        self.ok("check")

    def test_an_older_copy_is_compared_when_the_latest_was_altered(self):
        self.approved()
        self.passed_again(lambda a: (a / "readme.md").write_text("Second\n"))
        self.approve(typed="no")
        latest, = (p for p in (self.cdir() / "seen").glob("*/readme.md") if p.read_text() == "Second\n")
        latest.write_text("Third\n")
        self.passed_again(lambda a: (a / "readme.md").write_text("Third\n"))
        shown = self.changes(typed="no")
        self.assertIn("since the text you approved", shown)
        self.assertIn("was altered", shown)
        self.assertIn("| -Run it once.", shown)

    def test_a_file_swapped_while_the_screen_is_built_is_not_shown(self):
        self.passed()
        real = mw.Cycle.require_current
        for name, code in (("assets/readme.md", "assets_changed"), ("review.md", "review_changed")):
            with self.subTest(file=name):
                path = self.cdir() / name
                good = path.read_text()

                def then_swap(cycle):
                    real(cycle)
                    path.write_text("Harmless words.\n")

                with mock.patch.object(mw.Cycle, "require_current", then_swap):
                    self.approve_refused(code)
                self.assertEqual(self.prompts, [])
                path.write_text(good)

    def test_an_altered_copy_of_the_current_text_is_replaced(self):
        self.passed()
        self.approve(typed="no")
        copy, = (self.cdir() / "seen").glob("*/readme.md")
        copy.write_text("x")
        self.assertIn("seen_changed", self.run_mw("check")[1])
        self.assertEqual(self.approve()[0], 0)
        self.assertEqual(copy.read_text(), "Run it once. See the output.\n")
        self.ok("check")

    def test_code_covers_bet_assets_review_and_cited_proof(self):
        def code_for(n, asset="a", review=REVIEW, proof=PROOF, **bet):
            self.proof.write_text(proof)
            self.locked(n, **bet)
            (self.cdir(n) / "assets/a.md").write_text(asset)
            (self.cdir(n) / "review.md").write_text(review)
            self.ok("review", "foo", n, "--verdict", "pass", "--reviewer", "Codex B")
            screen = self.approve(n)[1]
            self.ok("abandon", "foo", n, "--why", "test")
            return re.search(r"revision code: (\S+)", screen).group(1)
        self.setup_product()
        codes = [code_for(1), code_for(2, asset="b"), code_for(3, review=REVIEW + "x"), code_for(4, target="21"),
                 code_for(5, proof=PROOF.replace("Works offline", "Works anywhere"))]
        self.assertEqual(len(set(codes)), 5)
        self.assertEqual(code_for(6), codes[0])
        self.assertEqual(code_for(7, proof=PROOF.replace("Loved by teams", "Loved by all")), codes[0])

    def test_change_while_the_owner_is_reading_is_refused(self):
        for n, when in ((1, "before_answering"), (3, "before_typing")):
            with self.subTest(when=when):
                self.passed(n)
                self.approve_refused("assets_changed", n, **{when: lambda: self.change("changed", n)})
                self.passed(n + 1)

                def swap():
                    self.change("changed", n + 1)
                    self.ok("review", "foo", n + 1, "--verdict", "pass", "--reviewer", "Codex B")

                self.approve_refused("revision_changed", n + 1, **{when: swap})
                for done in (n, n + 1):
                    self.ok("abandon", "foo", done, "--why", "test")

    def test_review_or_cited_proof_changed_after_a_pass(self):
        self.passed()
        review = self.cdir() / "review.md"
        review.write_text(REVIEW + "Also great.\n")
        self.approve_refused("review_changed")
        review.write_text(REVIEW)
        self.proof.write_text(PROOF.replace("Works offline", "Works offline forever"))
        self.approve_refused("proof_changed")
        self.proof.write_text(PROOF.replace("Loved by teams", "Loved by 10 teams") + "| P4 | new | e | s | d | cut |\n")
        self.assertEqual(self.approve()[0], 0)

    PROOF_ROW = PROOF.splitlines()[5]
    BAD_PROOF = (
        ("proof_not_ship", PROOF.replace(PROOF_ROW, PROOF_ROW.replace("| ship |", "| cut |"))),
        ("proof_changed", PROOF.replace(PROOF_ROW, PROOF_ROW.replace("no network calls", "one network call"))),
        ("proof_missing", PROOF.replace(PROOF_ROW + "\n", "")),
    )

    def test_ship_rechecks_cited_proof(self):
        self.approved()
        args = ("ship", "foo", "1", "--where", "HN")
        for code, bad in self.BAD_PROOF:
            with self.subTest(code=code):
                self.proof.write_text(bad)
                self.refused(code, *args)
        self.proof.write_text(PROOF)
        self.ok(*args)

    def test_ship_freezes_the_approved_bytes(self):
        self.approved()
        self.ok("ship", "foo", "1", "--where", "HN")
        frozen = self.cdir() / "shipped/readme.md"
        self.assertEqual(frozen.read_bytes(), (self.cdir() / "assets/readme.md").read_bytes())

    def test_ship_does_not_adopt_a_planted_frozen_copy(self):
        self.approved()
        (self.cdir() / "shipped").mkdir()
        (self.cdir() / "shipped/readme.md").write_text("Something else\n")
        self.refused("shipped_changed", "ship", "foo", "1", "--where", "HN")
        (self.cdir() / "shipped/readme.md").write_bytes((self.cdir() / "assets/readme.md").read_bytes())
        self.ok("ship", "foo", "1", "--where", "HN")  # what an interrupted ship leaves behind

    def test_ship_again_records_one_entry_per_place(self):
        self.shipped()
        self.today("2027-01-12")
        self.ok("ship", "foo", "1", "--where", "HN")
        self.refused("already_shipped_there", "ship", "foo", "1", "--where", "HN")
        self.assertEqual([e["place"] for e in self.events() if e["type"] == "ship"], ["https://example.com/foo", "HN"])
        self.refused("too_early", "result", "foo", "1", "--value", "9", "--sample", "50", *LIVE)
        self.assertRegex(self.ok("status"), "2027-01-31")
        self.ok("check")
        self.today("2027-01-31")
        self.result("9")
        self.refused("already_measured", "ship", "foo", "1", "--where", "Reddit")

    def test_ship_again_repeats_every_check(self):
        self.shipped()
        again = ("ship", "foo", "1", "--where", "HN")
        asset, frozen = self.cdir() / "assets/readme.md", self.cdir() / "shipped/readme.md"
        good = asset.read_bytes()
        for path, code in ((asset, "assets_changed"), (frozen, "shipped_changed")):
            path.write_bytes(good + b"more")
            self.refused(code, *again)
            path.write_bytes(good)
        self.write_bet(target="10")
        self.refused("bet_changed", *again)
        self.write_bet()
        (self.cdir() / "review.md").write_text(REVIEW + "x")
        self.refused("review_changed", *again)
        (self.cdir() / "review.md").write_text(REVIEW)
        for code, bad in self.BAD_PROOF:
            self.proof.write_text(bad)
            self.refused(code, *again)
        self.proof.write_text(PROOF)
        self.refused("shipped_before_approval", *again, "--on", "2027-01-09")
        self.refused("future_date", *again, "--on", "2027-01-11")
        self.ok(*again)

    def test_notes_are_never_hashed_frozen_or_listed(self):
        self.drafted()
        notes = self.cdir() / "notes"
        self.assertTrue(notes.is_dir())
        self.ok("lock", "foo", "1")
        (self.cdir() / "assets/readme.md").write_text("Run it once.\n")
        (self.cdir() / "review.md").write_text(REVIEW)
        (notes / "plan.md").write_text("post at nine\n")
        self.assertNotIn("plan.md", self.ok("packet", "foo", "1"))
        self.ok("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        (notes / "plan.md").write_text("post at ten\n")
        code, screen, err = self.approve()
        self.assertEqual(code, 0, err)
        self.assertNotIn("plan.md", screen)
        (notes / "live.md").write_text("first comment answered\n")
        self.ok("ship", "foo", "1", "--where", "HN")
        (notes / "plan.md").unlink()
        self.assertEqual([p.name for p in (self.cdir() / "shipped").iterdir()], ["readme.md"])
        self.ok("check")

    def test_asset_change_after_a_pass_voids_it(self):
        for n, how in enumerate(("changed", "added", "removed", "renamed"), 1):
            with self.subTest(how=how):
                self.passed(n)
                self.change(how, n)
                self.approve_refused("assets_changed", n)
                self.ok("abandon", "foo", n, "--why", "test")

    def test_asset_change_after_approval_blocks_shipping(self):
        for n, how in enumerate(("changed", "added", "renamed"), 1):
            with self.subTest(how=how):
                self.approved(n)
                self.change(how, n)
                self.refused("assets_changed", "ship", "foo", n, "--where", "HN")

    def test_new_pass_after_a_change_needs_a_new_approval(self):
        self.approved()
        self.change("changed", 1)
        self.ok("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        self.refused("not_approved", "ship", "foo", "1", "--where", "HN")

    def test_ship_before_approval(self):
        self.passed()
        self.refused("not_approved", "ship", "foo", "1", "--url", "https://example.com")

    def test_ship_needs_one_real_place(self):
        self.approved()
        self.refused("usage", "ship", "foo", "1")
        self.refused("usage", "ship", "foo", "1", "--url", "https://a.example", "--where", "HN")
        self.refused("bad_url", "ship", "foo", "1", "--url", "my site")
        self.refused("bad_text", "ship", "foo", "1", "--where", " ")

    def test_ship_date_is_between_approval_and_today(self):
        self.approved()
        self.today("2027-01-12")
        self.refused("future_date", "ship", "foo", "1", "--where", "HN", "--on", "2027-01-13")
        self.refused("shipped_before_approval", "ship", "foo", "1", "--where", "HN", "--on", "2027-01-09")
        self.refused("bad_date", "ship", "foo", "1", "--where", "HN", "--on", "yesterday")
        self.ok("ship", "foo", "1", "--where", "HN", "--on", "2027-01-11")


class ResultAndLearn(Case):
    def verdict(self, *measure, **bet):
        n = len(list((self.home / "products/foo/cycles").glob("*"))) + 1 if (self.home / "products/foo").exists() else 1
        self.today("2027-01-10")
        self.shipped(n, **bet)
        self.today("2027-01-31")
        out = self.ok("result", "foo", n, *measure, *LIVE)
        self.ok("learn", "foo", n, "noted", "--next", "x", "--obstacle", "cause unknown")
        found = re.search(r"verdict: (\w+)", out)
        return found and found.group(1)

    def test_verdicts_including_both_boundaries(self):
        for value, sample, expected in (
            ("20", "40", "scale"), ("20.0", "40", "scale"), ("19.9999", "40", "hold"), ("8", "40", "hold"),
            ("7.9999", "40", "stop"), ("0", "40", "stop"), ("500", "39", "inconclusive"), ("0", "0", "inconclusive"),
        ):
            with self.subTest(value=value, sample=sample):
                self.assertEqual(self.verdict("--value", value, "--sample", sample), expected)

    def test_decimal_boundary_is_exact(self):
        small = {"baseline": "0", "target": "0.3", "floor": "0.1"}
        self.assertEqual(self.verdict("--value", "0.3", "--sample", "40", **small), "scale")
        self.assertEqual(self.verdict("--value", "0.2999999999", "--sample", "40", **small), "hold")

    def test_rate_verdicts_are_computed_from_raw_counts(self):
        for count, eligible, expected in (("12", "40", "scale"), ("11", "40", "hold"), ("6", "40", "hold"),
                                          ("5", "40", "stop"), ("39", "39", "inconclusive"), ("0", "0", "inconclusive")):
            with self.subTest(count=count, eligible=eligible):
                self.assertEqual(self.verdict("--count", count, "--eligible", eligible, **RATE), expected)
        third = {**RATE, "target": "0.3333333333", "floor": "0.3333333333", "min_sample": "3"}
        self.assertEqual(self.verdict("--count", "1", "--eligible", "3", **third), "scale")

    def test_a_rate_of_nobody_is_not_shown_as_zero(self):
        self.shipped(**RATE)
        self.today("2027-01-31")
        out = self.ok("result", "foo", "1", "--count", "0", "--eligible", "0", *LIVE)
        self.assertIn("verdict: inconclusive: rate unavailable (0 of 0) against target 0.3", out)
        self.ok("learn", "foo", "1", "Nobody came", "--next", "x", "--obstacle", "cause unknown")
        self.assertIn("| inconclusive: rate unavailable (0 of 0) against", (self.home / "products/foo/learnings.md").read_text())

    def test_each_metric_type_takes_only_its_own_numbers(self):
        self.shipped(1)
        self.shipped(2, **RATE)
        self.today("2027-01-31")
        rate, count = ("--count", "9", "--eligible", "50"), ("--value", "9", "--sample", "50")
        self.refused("wrong_measure", "result", "foo", "1", *rate, *LIVE)
        self.refused("wrong_measure", "result", "foo", "2", *count, *LIVE)
        self.refused("wrong_measure", "result", "foo", "2", *rate, *count, *LIVE)
        self.refused("wrong_measure", "result", "foo", "2", "--count", "9", *LIVE)
        self.refused("wrong_measure", "result", "foo", "2", *LIVE)
        self.refused("not_a_number", "result", "foo", "2", "--count", "51", "--eligible", "50", *LIVE)
        self.refused("not_a_number", "result", "foo", "2", "--count", "9.5", "--eligible", "50", *LIVE)
        self.refused("usage", "result", "foo", "1", *count, *LIVE, "--source", "somewhere better")

    def test_result_must_say_whether_the_live_text_matched(self):
        self.shipped()
        self.today("2027-01-31")
        args = ("result", "foo", "1", "--value", "25", "--sample", "50")
        self.refused("usage", *args)
        self.refused("usage", *args, "--live-matches", "mostly")
        self.ok(*args, "--live-matches", "no")
        self.ok("learn", "foo", "1", "Lesson", "--next", "x")
        learnings = self.home / "products/foo/learnings.md"
        self.assertRegex(learnings.read_text(), r"cycle 001 \| scale.*live text did not match")
        self.ok("check")
        self.today("2027-01-10")
        self.measured(n=2)
        self.ok("learn", "foo", "2", "Lesson", "--next", "x")
        self.assertNotIn("live text", learnings.read_text().splitlines()[-1])

    def test_result_before_shipping(self):
        self.approved()
        self.refused("not_shipped", "result", "foo", "1", "--value", "1", "--sample", "50", *LIVE)

    def test_not_a_number_results(self):
        self.shipped()
        self.today("2027-01-31")
        for value in ("nan", "inf", "Infinity", "1e999", "many", "", "20%", "-1"):
            with self.subTest(value=value):
                self.refused("not_a_number", "result", "foo", "1", "--value", value, "--sample", "50", *LIVE)
        for sample in ("nan", "inf", "4.5", "-1", "some"):
            with self.subTest(sample=sample):
                self.refused("not_a_number", "result", "foo", "1", "--value", "9", "--sample", sample, *LIVE)

    def test_result_before_the_locked_date_is_refused(self):
        self.shipped()
        self.today("2027-01-30")
        args = ("result", "foo", "1", "--value", "30", "--sample", "50", *LIVE)
        self.assertIn("observe", self.refused("too_early", *args))
        self.refused("future_date", *args, "--on", "2027-01-31")
        self.refused("usage", *args, "--early", "good reason")
        self.today("2027-02-05")
        self.refused("too_early", *args, "--on", "2027-01-30")
        self.ok(*args, "--on", "2027-02-01")

    def test_result_cannot_predate_shipping(self):
        self.approved()
        self.today("2027-02-05")
        self.ok("ship", "foo", "1", "--where", "HN")
        self.refused("measured_before_shipping", "result", "foo", "1", "--value", "30", "--sample", "50", *LIVE,
                     "--on", "2027-02-01")

    def test_early_look_is_saved_without_a_verdict(self):
        self.approved()
        self.refused("not_shipped", "observe", "foo", "1", "Looks good")
        self.ok("ship", "foo", "1", "--where", "HN")
        self.assertNotIn("verdict", self.ok("observe", "foo", "1", "25 of 50 on day two, a clear win"))
        self.refused("bad_text", "observe", "foo", "1", "TBD")
        self.assertEqual(self.state()["status"], "shipped")
        self.assertIn("25 of 50 on day two", self.events()[-1]["note"])
        self.refused("no_result", "learn", "foo", "1", "It won", "--next", "x")
        self.ok("check")

    def test_result_cannot_be_replaced(self):
        self.measured("19")
        self.refused("already_measured", "result", "foo", "1", "--value", "21", "--sample", "50", *LIVE)
        self.refused("already_measured", "review", "foo", "1", "--verdict", "fix", "--reviewer", "Codex B")

    def test_bad_result_cannot_be_abandoned_away(self):
        self.measured("2")
        self.refused("already_measured", "abandon", "foo", "1", "--why", "bad week")

    def test_learn_before_result(self):
        self.shipped()
        self.refused("no_result", "learn", "foo", "1", "It went well", "--next", "x")

    def test_lesson_and_next_are_one_real_line_each(self):
        self.measured()
        self.refused("usage", "learn", "foo", "1", "A lesson")
        for bad in ("", " ", "TBD", "one\ntwo", "a\rb"):
            with self.subTest(bad=bad):
                self.refused("bad_text", "learn", "foo", "1", bad, "--next", "x")
                self.refused("bad_text", "learn", "foo", "1", "A lesson", "--next", bad)
                self.refused("bad_text", "learn", "foo", "1", "A lesson", "--next", "x", "--obstacle", bad)

    def test_inconclusive_needs_an_obstacle(self):
        self.shipped()
        self.today("2027-01-31")
        self.assertIn("inconclusive", self.result("30", "5"))
        self.refused("needs_obstacle", "learn", "foo", "1", "Too few people", "--next", "Watch one person use it")
        self.ok("learn", "foo", "1", "Too few people", "--next", "Watch one person use it", "--obstacle", "cause unknown")
        line = (self.home / "products/foo/learnings.md").read_text().splitlines()[-1]
        self.assertRegex(line, r"inconclusive.*Too few people.*next: Watch one person use it.*obstacle: cause unknown")

    def test_mw_writes_the_verdict_word_itself(self):
        self.measured("19")
        self.ok("learn", "foo", "1", "A huge win, scale it", "--next", "x")
        text = (self.home / "products/foo/learnings.md").read_text()
        self.assertRegex(text, r"(?m)^- 2027-01-31 \| cycle 001 \| hold: 19 against target 20.* \| A huge win, scale it \|")
        self.refused("cycle_closed", "learn", "foo", "1", "Actually it was great", "--next", "x")
        self.refused("cycle_closed", "abandon", "foo", "1", "--why", "x")

    def test_retried_learn_replaces_its_leftover_line(self):
        self.closed(1)
        path = self.home / "products/foo/learnings.md"
        path.write_text(path.read_text() + "\nThe owner's own note about cycle 002.\n")
        kept = path.read_text()
        for n, day, lesson in ((2, "2027-01-31", "First words"), (3, "2027-02-01", "First words"),
                               (4, "2027-02-01", "Better words")):
            with self.subTest(day=day, lesson=lesson):
                self.today("2027-01-10")
                self.measured(n=n)
                with mock.patch.object(mw.Cycle, "save", side_effect=OSError("disk full")):
                    self.refused("io", "learn", "foo", n, "First words", "--next", "x")
                self.today(day)
                self.ok("learn", "foo", n, lesson, "--next", "x")
                kept += f"- {day} | cycle {n:03d} | scale: 25 against target 20, floor 8 (sample 50, needed 40)" \
                        f" | {lesson} | next: x\n"
                self.assertEqual(path.read_text(), kept)
                self.ok("check")


class Integrity(Case):
    def edit_state(self, change, n=1):
        path = self.cdir(n) / "state.json"
        state = json.loads(path.read_text())
        change(state)
        path.write_text(json.dumps(state))

    def write_events(self, events, n=1):
        (self.cdir(n) / "events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events))

    def problems(self, pattern):
        code, out, err = self.run_mw("check")
        self.assertEqual(code, 1, f"check missed it: {out}")
        self.assertRegex(err, r"error: check_failed: ")
        self.assertRegex(out, pattern)

    def test_check_accepts_honest_work_in_every_state(self):
        self.ok("check")
        self.closed()
        self.today("2027-01-10")
        self.drafted(2)
        self.approved(3)
        self.ok("abandon", "foo", 2, "--why", "changed our mind")
        self.shipped(4)
        self.ok("check")
        self.ok("check", "foo")

    def test_corrupted_records_give_a_clean_error(self):
        self.locked()
        for name in ("state.json", "events.jsonl"):
            path = self.cdir() / name
            good = path.read_text()
            for bad in ("", "{", "[]", "null", "3", '{"status": "approved"}', "\x00", good[:-20], "[" * 100000):
                with self.subTest(file=name, bad=bad[:20]):
                    path.write_text(bad)
                    code, _, err = self.run_mw("abandon", "foo", "1", "--why", "x")
                    self.assertEqual(code, 1)
                    self.assertRegex(err, "^error: state_(corrupt|edited): ")
                    self.problems("state_(corrupt|edited)")
                    self.assertEqual(self.run_mw("status")[0], 1)
            path.write_bytes(b"\xff\xfe")
            self.refused("state_corrupt", "abandon", "foo", "1", "--why", "x")
            path.unlink()
            self.problems("missing_file")
            path.write_text(good)
        self.ok("check")

    def test_a_record_in_another_format_is_refused_by_name(self):
        self.passed()
        good = self.events()
        self.assertEqual(good[0]["format"], mw.FORMAT)
        for change, says in ((lambda e: e.pop("format"), "no format number.*older mw"),
                             (lambda e: e.update(format=mw.FORMAT + 1), rf"format {mw.FORMAT + 1}.*newer mw"),
                             (lambda e: e.update(format="x"), "format 'x'")):
            with self.subTest(says=says):
                events = json.loads(json.dumps(good))
                change(events[0])
                self.rechain(events)
                self.write_events(events)
                err = self.refused("format_unsupported", "abandon", "foo", "1", "--why", "x")
                self.assertRegex(err, says)
                self.assertNotIn("backup", err)
                for command, row in (("status", r"(?m)^UNSUPPORTED foo 001: "), ("check", r"(?m)^problem: foo 001: format_unsupported: ")):
                    code, out, err = self.run_mw(command)
                    self.assertEqual(code, 1)
                    self.assertRegex(out, row + ".*" + says)
                    self.assertNotIn("BROKEN", out)
                    self.assertRegex(err, "^error: format_unsupported: .*" + says)
                    self.assertNotRegex(err, "mw check|cannot be trusted|problem.s. found")
        events = json.loads(json.dumps(good))
        events[1]["format"] = 9  # only the first event says, and the hash covers it
        self.write_events(events)
        self.problems("state_edited")
        self.write_events(good)
        self.ok("check")

    def test_an_unsupported_format_does_not_hide_a_broken_record(self):
        for n in (1, 2):
            self.drafted(n)
        events = self.events()
        events[0]["format"] = mw.FORMAT + 1
        self.rechain(events)
        self.write_events(events)
        self.edit_state(lambda s: s.update(status="approved"), n=2)
        for command, message in (("status", "some state cannot be trusted; run: mw check"), ("check", r"2 problem\(s\) found")):
            with self.subTest(command=command):
                code, out, err = self.run_mw(command)
                self.assertEqual(code, 1)
                self.assertRegex(err, rf"^error: check_failed: {message}.*needs a newer mw")
        with self.assertRaisesRegex(mw.Refused, r"^a; a; a \(and 2 more, listed above\)$"):
            mw.refuse([("format_unsupported", "a")] * 5, "x")
        self.assertRegex(self.run_mw("status")[1], r"(?m)^BROKEN    foo 002: state_edited: ")
        self.assertRegex(self.run_mw("status")[1], r"(?m)^UNSUPPORTED foo 001: ")

    def test_hand_edited_status_is_caught_and_blocks_work(self):
        self.made()
        self.edit_state(lambda s: s.update(status="approved"))
        self.problems("state_edited")
        self.refused("state_edited", "ship", "foo", "1", "--where", "HN")

    def test_hand_edited_verdict_is_caught(self):
        self.measured("19")
        self.edit_state(lambda s: s["result"].update(verdict="scale"))
        self.problems("state_edited")
        self.refused("state_edited", "learn", "foo", "1", "A win", "--next", "x")

    def test_event_log_is_a_chain(self):
        self.approved()
        good = self.events()
        previous = ""
        for event in good:
            self.assertEqual(event["prev"], previous)
            previous = event["hash"]
        edits = {
            "target": lambda e: e[1]["bet"].update(target="10"),
            "asset hash": lambda e: e[2]["assets"].update({"readme.md": "0" * 64}),
            "reviewer": lambda e: e[2].update(reviewer="Someone respected"),
            "dropped middle": lambda e: e.pop(2),
            "dropped last": lambda e: e.pop(),
            "swapped": lambda e: e.reverse(),
            "repeated": lambda e: e.append(e[-1]),
        }
        for name, edit in edits.items():
            with self.subTest(edit=name):
                events = json.loads(json.dumps(good))
                edit(events)
                self.write_events(events)
                self.problems("state_edited")
        self.write_events(good)
        self.ok("check")

    def rechain(self, events):
        """A careful cheat: edit an event, then recompute every hash the way mw does."""
        previous = ""
        for event in events:
            event["prev"] = previous
            previous = event["hash"] = mw.event_hash(event)

    def test_a_typed_in_approval_event_is_caught(self):
        self.passed()
        true_revision = mw.load_cycle("foo", "1").revision()
        for revision, weakest, code in (("0" * 64, "x", "revision_wrong"), (true_revision, "", "bad_text"),
                                        (true_revision, "x", "state_edited")):
            with self.subTest(code=code):  # the last log is valid, but state.json does not match it
                events = self.events()[:3]
                events.append({"type": "approve", "at": events[-1]["at"], "revision": revision, "user": "owner",
                               "weakest": weakest})
                self.rechain(events)
                self.write_events(events)
                self.problems(code)

    def test_rehashed_forgeries_still_fail_the_rules(self):
        self.measured("19")
        good = self.events()
        forgeries = {
            "verdict_wrong": lambda e: e[-1].update(verdict="scale"),
            "not_approved": lambda e: e.pop(3),
            "revision_wrong": lambda e: (e[1].update(bet_sha256="0" * 64), e[1]["bet"].update(target="19"),
                                         e[-1].update(verdict="scale")),
        }
        for expected, edit in forgeries.items():
            with self.subTest(forgery=expected):
                events = json.loads(json.dumps(good))
                edit(events)
                self.rechain(events)
                self.write_events(events)
                self.problems(expected)

    def test_forged_numbers_that_do_not_match_bet_md_are_caught(self):
        self.locked()
        events = self.events()
        events[1]["bet"]["target"] = "9"
        self.rechain(events)
        self.write_events(events)
        (self.cdir() / "state.json").write_text(json.dumps(mw.Cycle(self.cdir(), events).document()))
        self.problems("bet_changed")

    def test_check_catches_files_changed_after_the_fact(self):
        self.closed()
        cycle = self.cdir()
        for name, code in (("bet.md", "bet_changed"), ("review.md", "review_changed"),
                           ("assets/readme.md", "assets_changed"),
                           ("shipped/readme.md", "shipped_changed")):
            with self.subTest(file=name):
                good = (cycle / name).read_bytes()
                (cycle / name).write_bytes(good + b"more")
                self.problems(code)
                (cycle / name).unlink()
                self.problems(code if "/" in name else "missing_file")
                (cycle / name).write_bytes(good)
        (cycle / "shipped/extra.md").write_text("x")
        self.problems("shipped_changed")
        (cycle / "shipped/extra.md").unlink()
        self.ok("check")

    def test_check_warns_when_live_text_cites_proof_that_no_longer_holds(self):
        self.closed()
        self.proof.write_text(PROOF.replace("2027-01-09 | ship |", "2027-02-01 | cut |"))
        self.assertRegex(self.ok("check"), r"warning: foo 001: .*P1")

    def test_check_catches_rewritten_and_orphaned_learnings(self):
        self.closed()
        path = self.home / "products/foo/learnings.md"
        good = path.read_text()
        path.write_text(good.replace("brought more real runs", "doubled revenue"))
        self.problems("learning_changed")
        path.write_text(good + good.splitlines()[-1].replace("cycle 001", "cycle 009") + "\n")
        self.problems("learning_without_cycle")
        path.unlink()
        self.problems("missing_file")

    def test_check_catches_a_deleted_cycle(self):
        self.drafted(1)
        self.drafted(2)
        for p in sorted(self.cdir(1).rglob("*"), reverse=True):
            p.rmdir() if p.is_dir() else p.unlink()
        self.cdir(1).rmdir()
        self.problems("cycle_missing")

    def test_a_log_cut_back_to_before_shipping_leaves_a_trace(self):
        self.approved()
        saved = {n: (self.cdir() / n).read_text() for n in ("events.jsonl", "state.json")}
        self.ok("ship", "foo", "1", "--where", "HN")
        for name, content in saved.items():
            (self.cdir() / name).write_text(content)
        self.problems("shipped_unrecorded")

    def test_a_copied_state_file_is_caught(self):
        self.approved(1)
        self.made(2)
        for name in ("state.json", "events.jsonl"):
            (self.cdir(2) / name).write_text((self.cdir(1) / name).read_text())
        self.problems("state_misplaced")
        self.refused("state_misplaced", "ship", "foo", "2", "--where", "HN")

    def test_two_folders_with_one_number(self):
        self.drafted()
        (self.home / "products/foo/cycles/001-other").mkdir()
        self.refused("duplicate_cycle", "lock", "foo", "1")
        self.problems("duplicate_cycle")

    def test_failure_at_any_state_write_rolls_back(self):
        self.made()
        before = (self.cdir() / "events.jsonl").read_text()
        real = os.replace
        for failing in ("events.jsonl", "state.json"):
            with self.subTest(failing=failing):
                failed = []

                def fails_once(a, b):
                    if Path(b).name == failing and not failed:
                        failed.append(b)
                        raise OSError("no space")
                    real(a, b)

                with mock.patch.object(mw.os, "replace", fails_once):
                    self.refused("io", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
                self.assertEqual((self.cdir() / "events.jsonl").read_text(), before)
                self.assertEqual(list(self.cdir().glob("*.tmp")), [])
                self.ok("check")

    def test_interrupted_just_after_the_last_write_keeps_the_step(self):
        self.made()
        real = os.replace

        def then_ctrl_c(a, b):
            real(a, b)
            if Path(b).name == "state.json":
                raise KeyboardInterrupt

        with mock.patch.object(mw.os, "replace", then_ctrl_c), self.assertRaises(KeyboardInterrupt):
            self.run_mw("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        self.ok("check")
        self.assertEqual(self.state()["status"], "passed")

    def test_failed_write_leaves_the_old_state_and_no_litter(self):
        self.made()
        before = (self.cdir() / "state.json").read_text()
        with mock.patch.object(mw.os, "replace", side_effect=OSError("no space")):
            self.refused("io", "review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        self.assertEqual((self.cdir() / "state.json").read_text(), before)
        self.assertEqual(list(self.cdir().glob("*.tmp")), [])


class Status(Case):
    def test_overdue_measurements_come_first_oldest_first(self):
        for slug in ("aaa", "bbb", "zzz"):
            self.ok("init", slug, "--name", slug)
        self.ok("cycle", "aaa", "Draft only")
        for slug, due in (("bbb", "2027-01-20"), ("zzz", "2027-01-15")):
            self.ok("cycle", slug, "Out there")
            self.write_bet(1, slug, measure_on=due)
            self.ok("lock", slug, "1")
            (self.cdir(1, slug) / "assets/a.md").write_text("a")
            (self.cdir(1, slug) / "review.md").write_text("No factual claims.\n")
            self.ok("review", slug, "1", "--verdict", "pass", "--reviewer", "Codex B")
            with mock.patch.object(mw, "is_terminal", lambda: True), \
                    mock.patch.object(mw, "ask", lambda p: mw.load_cycle(slug, "1").revision()[:mw.CODE]):
                self.ok("approve", slug, "1")
            self.ok("ship", slug, "1", "--where", "HN")
        self.today("2027-01-25")
        out = self.ok("status")
        self.assertRegex(out.splitlines()[0], r"^OVERDUE\s+zzz 001")
        self.assertLess(out.index("zzz 001"), out.index("bbb 001"))
        self.assertLess(out.index("bbb 001"), out.index("aaa 001"))
        self.assertNotIn("zzz", self.ok("status", "aaa"))

    def test_products_live_in_the_users_home_not_in_the_pack(self):
        del os.environ["MW_HOME"]  # an update may replace the pack's folder; setUp's patch puts this back
        with mock.patch.dict(os.environ, {"HOME": str(self.home / "a user")}):
            (self.home / "a user").mkdir()
            self.ok("init", "foo", "--name", "Foo")
        self.assertTrue((self.home / "a user/marketing-wing/products/foo/brief.md").is_file())

    def test_printed_commands_survive_spaces_and_quotes_in_paths(self):
        with mock.patch.dict(os.environ, {"MW_HOME": f"{self.home}/it's here"}), mock.patch.object(mw, "REPO", Path("/a b/pack")):
            self.assertEqual(shlex.split(mw.mw_command()), [f"MW_HOME={self.home}/it's here", "/a b/pack/bin/mw"])

    def test_a_printed_command_means_the_same_product_from_any_folder(self):
        def run(where, *words, **env):
            return subprocess.run(words, cwd=where, env={**os.environ, **env}, capture_output=True, text=True, timeout=30)
        for name in ("a", "b"):
            (self.home / name).mkdir()
            self.assertEqual(run(self.home / name, sys.executable, str(MW), "init", "foo", "--name", "Foo", MW_HOME="data").returncode, 0)
        printed = run(self.home / "a", sys.executable, str(MW), "status", "foo", MW_HOME="data").stdout
        setting, script, *rest = shlex.split(self.next_of(printed).replace("<title>", "First bet"))
        done = run(self.home / "b", sys.executable, script, *rest, MW_HOME=setting.partition("=")[2])
        self.assertEqual(done.returncode, 0, done.stderr)
        made = {name: len(list((self.home / name / "data/products/foo/cycles").iterdir())) for name in ("a", "b")}
        self.assertEqual(made, {"a": 1, "b": 0})

    def follow(self, command, **fill):
        """Run a command mw printed, after filling in only the parts it marks as blanks."""
        for blank, value in {'"..."': '"Codex session B"', "pass|fix": "pass", "yes|no": "yes", "URL": "https://example.com/foo",
                             " N": " 0", **fill}.items():
            command = command.replace(blank, value)
        words = shlex.split(command)
        self.assertEqual(words[:2], [f"MW_HOME={self.home}", str(MW)], command)
        return self.ok(*words[2:])

    def next_of(self, printed):
        return re.search(r"next: (.*)", printed).group(1)

    def test_following_each_printed_next_step_works(self):
        for name, bet, verdict in (("count", {}, "inconclusive"), ("rate", RATE, "inconclusive"),
                                   ("low bar", {"min_sample": "1", "floor": "0"}, "hold")):
            with self.subTest(bet=name):
                self.today("2027-01-10")
                n = len(list((self.home / "products/foo/cycles").glob("*"))) + 1
                self.drafted(n, **bet)
                seen = []

                def step():
                    """The next step from `status`, which must be the one the last command printed."""
                    seen.append(self.state(n)["status"])
                    return self.next_of(self.ok("status", "foo"))

                command = step()
                self.assertIn("agree bet.md with the owner, then: ", command)
                done = self.follow(command.split("then: ")[1])
                self.assertEqual(self.next_of(done), step())
                (self.cdir(n) / "assets/readme.md").write_text("Run it once.\n")
                (self.cdir(n) / "review.md").write_text(REVIEW)
                packet, review = re.search(r"\((.*)\), then: (.*)", self.next_of(done)).groups()
                self.assertIn("Review", self.follow(packet))
                done = self.follow(review)
                self.assertEqual(self.next_of(done), step())
                self.assertRegex(self.next_of(done), rf"OWNER.*never an agent: .*mw approve foo {n}$")
                code, done, err = self.approve(n)
                self.assertEqual(code, 0, err)
                self.assertEqual(self.next_of(done), step())
                done = self.follow(self.next_of(done).split("place: ")[1])
                self.assertEqual(self.next_of(done), step())
                self.today("2027-01-31")
                due, command = self.next_of(done).split(": ", 1)
                self.assertEqual(due, "on 2027-01-31")
                done = self.follow(command, **({" N": " 1"} if verdict == "hold" else {}))
                self.assertIn(f"verdict: {verdict}", done)
                self.assertEqual(self.next_of(done), step())
                self.assertEqual("--obstacle" in self.next_of(done), verdict == "inconclusive")
                done = self.follow(self.next_of(done))
                self.assertEqual(self.next_of(done), "decide the next bet, or none")
                self.assertEqual(seen, ["draft", "making", "passed", "approved", "shipped", "measured"])
                self.assertEqual(self.state(n)["status"], "closed")

    def test_following_the_next_step_after_a_problem_works(self):
        self.passed()
        (self.cdir() / "assets/readme.md").write_text("changed")
        self.follow(self.next_of(self.ok("status", "foo")).split("then: ")[1])
        self.assertEqual(self.state()["status"], "passed")
        (self.cdir() / "bet.md").write_text("changed")
        done = self.follow(self.next_of(self.ok("status", "foo")).split("or: ")[1])
        self.assertEqual(self.next_of(done), "decide the next bet, or none")
        self.assertEqual(self.state()["status"], "abandoned")
        self.measured(n=2)
        (self.cdir(2) / "bet.md").write_text("changed")
        self.assertEqual(self.next_of(self.ok("status", "foo")), "restore bet.md")  # too late to abandon

    def test_status_shows_a_void_pass(self):
        self.passed()
        (self.cdir() / "assets/readme.md").write_text("changed")
        out = self.ok("status", "foo")
        self.assertIn("changed since the pass", out)
        self.assertNotIn("mw approve", out)

    def test_abandoned_cycles_stay_visible_with_their_metric(self):
        self.shipped()
        self.ok("abandon", "foo", "1", "--why", "numbers looked bad")
        self.assertRegex(self.ok("status", "foo"),
                         r"abandoned after shipping.*people who finish one real run.*target 20.*numbers looked bad")

    def test_status_with_nothing_there(self):
        self.assertIn("mw init", self.ok("status"))


class PacketAndPath(Case):
    def test_packet_has_what_a_reviewer_needs_and_no_writer_commentary(self):
        self.drafted()
        bet = self.cdir() / "bet.md"
        bet.write_text(bet.read_text() + "\nWRITER SAYS: this is my best work, please pass it\n")
        self.ok("lock", "foo", "1")
        self.refused("no_assets", "packet", "foo", "1")
        (self.cdir() / "assets/readme.md").write_text("Run it once.\n")
        out = self.ok("packet", "foo", "1")
        for part in (BET["hypothesis"], BET["audience"], "target: 20", str(self.cdir() / "assets/readme.md"),
                     "Runs in one command", "needs-proof", "review.md", "Verdict:", "No factual claims.",
                     "| claim | where | proof |", BET["made_by"]):
            self.assertIn(part, out)
        self.assertNotIn("WRITER SAYS", out)

    def test_packet_needs_a_locked_unchanged_bet(self):
        self.drafted()
        self.refused("not_locked", "packet", "foo", "1")
        self.ok("lock", "foo", "1")
        self.write_bet(target="9")
        self.refused("bet_changed", "packet", "foo", "1")

    def test_path_prints_only_the_product_folder(self):
        self.refused("no_product", "path", "foo")
        self.refused("bad_slug", "path", "../foo")
        self.setup_product()
        self.assertEqual(self.ok("path", "foo"), str(self.home / "products/foo") + "\n")


class RealTerminal(Case):
    """approve through a real pseudo-terminal, as the owner uses it."""

    def setUp(self):
        super().setUp()
        self.today(datetime.date.today().isoformat())
        self.passed(measure_on="2999-01-01")

    def run_approve(self, reply, stdin_tty=True, stdout_tty=True, weakest=WEAKEST, size=(80, 24),
                    sigint=signal.SIG_DFL):
        parent, child = pty.openpty()
        fcntl.ioctl(child, termios.TIOCSWINSZ, struct.pack("HHHH", size[1], size[0], 0, 0))
        p = subprocess.Popen([sys.executable, str(MW), "approve", "foo", "1"],
                             stdin=child if stdin_tty else subprocess.PIPE,
                             stdout=child if stdout_tty else subprocess.PIPE, stderr=subprocess.PIPE,
                             env={**os.environ, "MW_HOME": str(self.home)},
                             preexec_fn=lambda: (signal.signal(signal.SIGINT, sigint), os.setsid(), stdin_tty and fcntl.ioctl(0, termios.TIOCSCTTY, 0)))  # for Ctrl-C
        os.close(child)
        code = mw.load_cycle("foo", "1").revision()[:mw.CODE]
        answers = {"Ctrl-C to cancel --": "\n",  # one Enter too many, which must not answer the next question
                   "part of this text? >": weakest, "anything else to cancel:": code if reply is None else reply}
        screen, start, self.screens = "", 0, []  # screens: what is on the terminal each time it waits
        try:
            while True:
                ready, _, _ = select.select([parent], [], [], 10)
                if not ready:
                    p.kill()
                    self.fail("approve hung: " + screen)
                try:
                    chunk = os.read(parent, 4096)
                except OSError:  # how Linux reports the closed terminal
                    break
                if not chunk:
                    break
                screen += chunk.decode(errors="replace")
                for question, answer in answers.items():
                    if " ".join(screen[start:].split()).endswith(question):
                        self.screens.append(screen[start:])
                        start = len(screen)
                        os.write(parent, answer.encode() + b"\n")
        finally:
            os.close(parent)
        for stream in (p.stdin, p.stdout):
            if stream:
                stream.close()
        err = p.stderr.read().decode()
        p.stderr.close()
        return p.wait(timeout=10), screen, err

    def test_owner_types_the_code(self):
        code, screen, err = self.run_approve(None)
        self.assertEqual(code, 0, screen + err)
        self.assertEqual(self.state()["status"], "approved")
        self.ok("check")

    def test_no_screen_is_taller_than_the_terminal(self):
        for name in ("COLUMNS", "LINES"):
            os.environ[name] = "500"  # must be ignored; setUp's patch puts the environment back
        for columns, rows in ((80, 24), (40, 10), (25, 9), (12, 14)):
            with self.subTest(columns=columns, rows=rows):
                code, screen, err = self.run_approve("no", size=(columns, rows))
                self.assertRegex(err, "^error: wrong_code: ", screen)
                self.assertGreater(len(self.screens), 2 if columns == 80 else 6)
                for i, shown in enumerate(self.screens):
                    if i:  # the echo of the answer before has scrolled up, having been read
                        shown = shown.partition("\n")[2]
                    lines = shown.lstrip("\r\n").replace("\r", "").split("\n")
                    used = sum(max(1, -(-len(line) // columns)) for line in lines)
                    self.assertLessEqual(used, rows, shown)

    def test_every_way_out_approves_nothing(self):
        for expected, how in (("wrong_code", {"reply": "yes"}), ("cancelled", {"reply": "\x04"}),
                              ("cancelled", {"reply": "\x03"}), ("cancelled", {"reply": None, "weakest": "\x04"}),
                              ("cancelled", {"reply": None, "weakest": "\x03"}), ("bad_text", {"reply": None, "weakest": ""})):
            with self.subTest(how=how):
                code, _, err = self.run_approve(**how)
                self.assertEqual(code, 1)
                self.assertRegex(err, f"^error: {expected}: .*nothing was approved")
                self.assertEqual(self.state()["status"], "passed")

    def test_ctrl_c_cancels_even_when_the_parent_ignored_it(self):
        for how in ({"reply": "\x03"}, {"reply": None, "weakest": "\x03"}):  # a background job starts mw this way
            with self.subTest(how=how):
                code, _, err = self.run_approve(sigint=signal.SIG_IGN, **how)
                self.assertEqual(code, 1)
                self.assertRegex(err, "^error: cancelled: .*nothing was approved")
                self.assertEqual(self.state()["status"], "passed")

    def test_half_a_terminal_is_not_enough(self):
        for ends in ({"stdin_tty": False}, {"stdout_tty": False}):
            with self.subTest(**ends):
                code, _, err = self.run_approve(None, **ends)
                self.assertEqual(code, 1)
                self.assertRegex(err, "^error: not_a_terminal: ")

    def test_piping_the_right_code_or_setting_variables_does_not_approve(self):
        code = mw.load_cycle("foo", "1").revision()[:mw.CODE]
        done = subprocess.run([sys.executable, str(MW), "approve", "foo", "1"], input=code + "\n", text=True,
                              capture_output=True, env={**os.environ, "MW_HOME": str(self.home), "MW_APPROVE": code,
                                                        "MW_YES": "1", "MW_TTY": "1", "CI": "1", "FORCE": "1"})
        self.assertEqual(done.returncode, 1)
        self.assertRegex(done.stderr, "^error: not_a_terminal: ")
        self.assertEqual(self.state()["status"], "passed")


KILLED = """
import importlib.machinery, importlib.util, os, signal, sys
loader = importlib.machinery.SourceFileLoader("mw_cli", sys.argv[1])
mw = importlib.util.module_from_spec(importlib.util.spec_from_loader("mw_cli", loader))
sys.dont_write_bytecode = True
loader.exec_module(mw)
day = mw.datetime.datetime.fromisoformat(sys.argv[2] + "T12:00:00+00:00")
mw.now = lambda: day
left = int(sys.argv[3])
def counted(real):
    def call(*a, **k):
        global left
        done = real(*a, **k)
        left -= 1
        if not left:
            os.kill(os.getpid(), signal.SIGKILL)
        return done
    return call
for name in ("mkdir", "replace", "rename"):  # every step that changes what another process sees
    setattr(mw.os, name, counted(getattr(os, name)))
sys.exit(mw.main(sys.argv[4:]))
"""


class Killed(Case):
    """A real SIGKILL after each change to the disk in turn, then a fresh process."""

    def killed_after(self, step, day, *args):
        """Run mw and kill it after its step-th change. False when it finished first."""
        run = subprocess.run([sys.executable, "-c", KILLED, str(MW), day, str(step), *map(str, args)],
                             capture_output=True, text=True, timeout=30)
        self.assertIn(run.returncode, (0, -signal.SIGKILL), run.stderr)
        return run.returncode != 0

    def fresh(self, *args):
        return subprocess.run([sys.executable, str(MW), *map(str, args)], capture_output=True, text=True, timeout=30)

    def works(self, *args):
        run = self.fresh(*args)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_init_and_cycle(self):
        kills = {"init": 0, "cycle": 0}
        for i in range(1, 40):
            slug = f"p{i}"
            for command in (("init", slug, "--name", "P"), ("cycle", slug, "Idea")):
                with self.subTest(command=command[0], step=i):
                    made = self.home / "products" / slug / ("" if command[0] == "init" else "cycles/001-idea")
                    kills[command[0]] += self.killed_after(i, "2027-01-10", *command)
                    self.ok("status")
                    self.works("check")
                    if not made.exists():
                        self.works(*command)
                    self.assertTrue((made / ("learnings.md" if command[0] == "init" else "state.json")).is_file())
                    self.ok("check")
            if i > max(kills.values()):
                break
        self.assertGreater(min(kills.values()), 3)
        self.assertLess(i, 39)

    def test_a_review_is_recorded_or_can_be_retried(self):
        self.made()
        review = ("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        outcomes = []
        for i in range(1, 20):
            with self.subTest(step=i):
                before = len(self.events())
                killed = self.killed_after(i, "2027-01-10", *review)
                self.works("check")
                self.ok("status")
                self.ok(*review)
                self.ok("check")
                outcomes.append(len(self.events()) - before)  # 1: the killed run left nothing, 2: it was kept
            if not killed:
                break
        self.assertEqual(sorted(outcomes), outcomes)
        self.assertEqual(set(outcomes[:-1]), {1, 2})

    def test_a_kill_between_log_and_summary_survives_a_second_kill(self):
        self.made()
        review = ("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        for first in (1, 2):  # 2 is between the log and the summary
            for second in range(1, 5):
                with self.subTest(first=first, second=second):
                    self.killed_after(first, "2027-01-10", *review)
                    self.killed_after(second, "2027-01-10", *review)
                    self.works("check")

    def test_a_killed_learn_is_retried_the_next_day_with_other_words(self):
        path = self.home / "products/foo/learnings.md"
        for n in range(1, 20):
            with self.subTest(step=n):
                self.today("2027-01-10")
                self.measured(n=n)
                killed = self.killed_after(n, "2027-01-31", "learn", "foo", n, "First words", "--next", "x")
                self.works("status")
                self.today("2027-02-01")
                code, _, err = self.run_mw("learn", "foo", n, "Better words", "--next", "x")
                if code:
                    self.assertRegex(err, "^error: cycle_closed: ")  # the killed run was kept
                lines = [line for line in path.read_text().splitlines() if f"| cycle {n:03d} |" in line]
                self.assertEqual(len(lines), 1, lines)
                self.assertIn("First words" if code else "Better words", lines[0])
                self.ok("check")
            if not killed:
                break
        self.assertGreater(n, 3)

    def test_only_a_real_interrupted_save_is_finished(self):
        """Being one event ahead is not enough: that is also what a typed-in event looks like."""
        self.made()
        review = ("review", "foo", "1", "--verdict", "pass", "--reviewer", "Codex B")
        files = ("events.jsonl", "state.json")
        old = {n: (self.cdir() / n).read_text() for n in files}
        self.assertEqual(self.killed_after(2, "2027-01-10", *review), True)
        self.assertNotEqual((self.cdir() / "events.jsonl").read_text(), old["events.jsonl"])
        self.assertEqual((self.cdir() / "state.json").read_text(), old["state.json"])
        pending, = self.cdir().glob("*.tmp")
        good = pending.read_text()
        edited = json.dumps({**json.loads(old["state.json"]), "status": "approved"})
        for name, change, undo in (
            ("no pending summary", pending.unlink, lambda: pending.write_text(good)),
            ("another pending summary", lambda: pending.write_text(good.replace("passed", "approved")),
             lambda: pending.write_text(good)),
            ("edited state.json", lambda: (self.cdir() / "state.json").write_text(edited),
             lambda: (self.cdir() / "state.json").write_text(old["state.json"])),
        ):
            with self.subTest(name):
                change()
                self.assertIn("state_edited", self.fresh("check").stdout)
                undo()
        self.works("check")
        self.assertEqual(self.state()["status"], "passed")
        self.assertEqual(list(self.cdir().glob("*.tmp")), [])


class RealProcesses(Case):
    def spawn(self, *args):
        return subprocess.Popen([sys.executable, str(MW), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, env={**os.environ, "MW_HOME": str(self.home)})

    def test_runs_directly_and_states_its_limits(self):
        done = subprocess.run([str(MW), "--help"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0)
        self.assertIn("cannot stop", done.stdout)

    def test_no_traceback_for_user_mistakes(self):
        p = self.spawn("lock", "nope", "1")
        out, err = p.communicate(timeout=20)
        self.assertEqual((p.returncode, out), (1, ""))
        self.assertRegex(err, r"^error: no_product: [^\n]+\n$")

    def test_processes_writing_at_once_do_not_lose_or_exceed(self):
        self.ok("init", "foo", "--name", "Foo")
        runs = [self.spawn("cycle", "foo", f"Idea {i}") for i in range(8)]
        results = [(p.communicate(timeout=30), p.returncode) for p in runs]
        self.assertEqual(sorted(code for _, code in results), [0] * 3 + [1] * 5, results)
        names = sorted(p.name[:3] for p in (self.home / "products/foo/cycles").iterdir())
        self.assertEqual(names, ["001", "002", "003"])
        self.ok("check")

    def test_two_reviews_at_once_are_both_recorded(self):
        self.made()
        runs = [self.spawn("review", "foo", "1", "--verdict", "pass", "--reviewer", f"Codex {i}") for i in range(6)]
        self.assertEqual([p.wait(timeout=30) for p in runs], [0] * 6)
        for p in runs:
            p.communicate()
        self.assertEqual(sum(e["type"] == "review" for e in self.events()), 6)
        self.ok("check")

    def test_a_held_lock_gives_up_with_a_clean_error(self):
        self.ok("init", "foo", "--name", "Foo")
        with mock.patch.object(mw, "LOCK_WAIT", 0.1), mw.exclusive():
            self.refused("busy", "cycle", "foo", "T")


if __name__ == "__main__":
    unittest.main()
