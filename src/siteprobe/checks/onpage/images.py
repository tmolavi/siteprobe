from typing import Any, Dict, List
from siteprobe.checks.base import BaseCheck
from siteprobe.models.finding import Finding, FindingCategory, RiskClass, Severity
from siteprobe.models.crawl import CrawlPage


class ImagesCheck(BaseCheck):
    id = "onpage.images"
    category = FindingCategory.ONPAGE_SEO
    name = "Image Alt Text & Optimization Check"
    description = "Checks for missing alt attributes and accessibility image metadata."

    def run(self, page: CrawlPage, all_pages: List[CrawlPage], context: Dict[str, Any]) -> List[Finding]:
        findings = []
        if page.status_code != 200:
            return findings

        missing_alt = [img.src for img in page.images if img.alt is None]
        if missing_alt:
            findings.append(Finding(
                id="onpage.images.missing_alt",
                category=self.category,
                severity=Severity.HIGH,
                confidence=1.0,
                url=page.url,
                title=f"{len(missing_alt)} image(s) missing alt attribute",
                evidence={"affected_images": missing_alt[:5], "total_missing": len(missing_alt)},
                why_it_matters="Alt text is required by WCAG accessibility guidelines for screen readers and allows search engines to index image context.",
                recommended_action="Add descriptive alt text to informative images, or alt=\"\" to purely decorative images.",
                auto_fixable=True,
                risk_class=RiskClass.SAFE_AUTOFIX,
                required_capability="source_code",
                verification_check="onpage.images",
            ))

        seen_alts: Dict[str, List[str]] = {}
        for img in page.images:
            if img.alt:
                seen_alts.setdefault(img.alt, []).append(img.src)
        dup_alts = {alt: srcs for alt, srcs in seen_alts.items() if len(srcs) > 1}
        if dup_alts:
            findings.append(Finding(
                id="onpage.images.duplicate_alt",
                category=self.category,
                severity=Severity.LOW,
                confidence=0.95,
                url=page.url,
                title=f"{len(dup_alts)} duplicate non-empty alt text value(s) across images",
                evidence={"duplicates": {k: len(v) for k, v in list(dup_alts.items())[:5]}},
                why_it_matters="Identical alt attributes across distinct images reduce semantic clarity for screen readers and image search.",
                recommended_action="Write unique, descriptive alt text for each distinct content image.",
                auto_fixable=False,
                risk_class=RiskClass.ADVISORY,
                required_capability="source_code",
                verification_check="onpage.images",
            ))
        return findings
