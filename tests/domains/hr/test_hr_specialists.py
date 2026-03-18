from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.protocols.plan import CandidatePath


def test_hr_adapter_builds_alignment_specialist_spec():
    adapter = HRDomainAdapter()
    path = CandidatePath(
        path_id="path_alignment",
        theme="jd_pbc_alignment",
        representation="feature_view",
        hypothesis="Alignment can be studied through matched role coverage and content overlap",
    )
    specs = adapter.build_specialist_specs([path])
    assert any(spec.theme == "jd_pbc_alignment" for spec in specs)
