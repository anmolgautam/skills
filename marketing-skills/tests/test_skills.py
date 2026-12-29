"""Static contract for the skills (docs/spec.md, "Rules for every skill")."""
import json, re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
EXPECTED = {
    "marketing-loop", "product-brief", "marketing-review", "measurement", "wedge-finder", "messaging",
    "customer-research", "competitive-intel", "pricing", "copywriting", "launch", "content-strategy",
    "social", "emails", "hacker-news", "github-open-source", "reddit", "seo",
}
BANNED = ["octolens", "introw", "partners.json", "productmarketfit.tech", "utm_source=", "?ref=",
          ".agents/product-marketing", ".claude/product-marketing", ".agents/developer-audience-context",
          "context/company.md", "context/positioning.md", "context/icp.md", "context/proof-library.md"]
ROOT_RULE = "`$MW_HOME` if set, otherwise `~/marketing-wing`"
MW_RULE = "`mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder."
PRODUCT = "<root>/products/<slug>/"
OWN_OPENING = {"product-brief", "marketing-loop"}


def present():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.exists() else []


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fields = {}
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            fields[k.strip()] = v.strip().strip('"')
    return fields


def every_skill(check):
    """Run one check against each skill and report every failing skill, not only the first."""
    def run(self):
        for d in present():
            with self.subTest(skill=d.name):
                check(self, d, (d / "SKILL.md").read_text(encoding="utf-8"))
    run.__name__ = check.__name__
    return run


class EverySkill(unittest.TestCase):

    @every_skill
    def test_frontmatter(self, d, t):
        f = front(t)
        self.assertEqual(f.get("name"), d.name)
        self.assertTrue(f.get("description", "").startswith("Use when"), "description must start 'Use when'")
        self.assertLessEqual(len(f["description"]), 350)

    @every_skill
    def test_length(self, d, t):
        self.assertLessEqual(len(t.split()), 1800)

    @every_skill
    def test_opening_and_credit(self, d, t):
        self.assertIn(ROOT_RULE, t)
        self.assertIn(PRODUCT, t)
        self.assertEqual(t.count(MW_RULE), 1)
        self.assertTrue((d / "../../bin/mw").resolve().is_file())
        self.assertNotIn("projects/marketing-wing", t)
        self.assertRegex(t, r"(?m)^## Do not use when$")
        self.assertRegex(t, r"(?m)^## A bad result$")
        if d.name not in OWN_OPENING:
            self.assertRegex(t, r"(?m)^## Before you start$")
            self.assertIn("`proof.md` and `learnings.md`", t)
        self.assertRegex(t, r"(?ms)^## Credit\n+.*(Adapted from|Original to marketing-wing)")

    @every_skill
    def test_references_resolve_and_are_used(self, d, t):
        named = set(re.findall(r"references/([\w.-]+\.md)", t))
        have = {p.name for p in (d / "references").glob("*")} if (d / "references").exists() else set()
        self.assertEqual(named, have, "references named in SKILL.md must equal files on disk")

    @every_skill
    def test_banned_text(self, d, t):
        for p in d.rglob("*.md"):
            low = p.read_text(encoding="utf-8").lower()
            for b in BANNED:
                self.assertIsNone(re.search(r"(?<![a-z])" + re.escape(b), low), f"{p.name} contains {b}")

    @every_skill
    def test_cross_references(self, d, t):
        for p in d.rglob("*.md"):
            for name in re.findall(r"marketing-wing:([a-z][a-z-]*[a-z])", p.read_text(encoding="utf-8")):
                self.assertIn(name, EXPECTED, f"{p.name} points to unknown skill {name}")

    @every_skill
    def test_no_code_or_hooks(self, d, t):
        extra = [str(p) for p in d.rglob("*") if p.is_file() and p.suffix != ".md"]
        self.assertEqual(extra, [])


class WholePlugin(unittest.TestCase):
    def test_exact_skill_set(self):
        self.assertEqual({p.name for p in present()}, EXPECTED)

    def test_description_budget(self):
        total = sum(len(front((d / "SKILL.md").read_text(encoding="utf-8")).get("description", "")) for d in present())
        self.assertLessEqual(total, 6000)

    def test_credits_cover_every_skill(self):
        text = (ROOT / "CREDITS.md").read_text(encoding="utf-8")
        for name in EXPECTED:
            self.assertIn(f"`{name}`", text)

    def test_every_licence_file_is_named_in_the_credits(self):
        text = (ROOT / "CREDITS.md").read_text(encoding="utf-8")
        for path in (ROOT / "licenses").iterdir():
            self.assertIn(path.name, text)

    def test_manifests_parse(self):
        self.assertEqual(json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["name"], "marketing-wing")

    @unittest.skipUnless((ROOT.parent / ".claude-plugin/marketplace.json").exists(), "an installed copy has no marketplace file")
    def test_marketplace_points_here(self):
        listed = json.loads((ROOT.parent / ".claude-plugin/marketplace.json").read_text())["plugins"][0]
        self.assertEqual((listed["name"], listed["source"]), ("marketing-wing", "./marketing-skills"))



PUBLISHING_GATE = (
    "**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. "
    "Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. "
    "A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. "
    "Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval."
)
MAKES_PUBLIC_TEXT = {"copywriting", "launch", "social", "emails", "hacker-news", "reddit",
                     "github-open-source", "content-strategy", "seo"}


class PublishingGate(unittest.TestCase):
    """Every skill that makes public text states the same gate, and keeps working files out of assets/."""

    def text(self, name):
        path = SKILLS / name / "SKILL.md"
        return path.read_text(encoding="utf-8")

    def test_same_gate_in_every_skill_that_makes_public_text(self):
        for name in sorted(MAKES_PUBLIC_TEXT):
            with self.subTest(skill=name):
                self.assertEqual(self.text(name).count(PUBLISHING_GATE), 1)

    def test_working_files_are_not_put_in_assets(self):
        working = re.compile(r"assets/[\w-]*(plan|check|map|facts|prep|setup|notes|findings)[\w-]*\.md")
        for path in sorted(SKILLS.rglob("*.md")):
            with self.subTest(file=str(path.relative_to(ROOT))):
                self.assertIsNone(working.search(path.read_text(encoding="utf-8")))



class LoopCommands(unittest.TestCase):
    """A command written out in a skill must be complete enough to run."""

    def test_result_commands_include_the_live_text_check(self):
        for path in sorted(SKILLS.rglob("*.md")):
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if re.search(r"mw`? result|--eligible E", line):
                    with self.subTest(file=str(path.relative_to(ROOT)), line=number):
                        self.assertIn("--live-matches", line)


if __name__ == "__main__":
    unittest.main()
