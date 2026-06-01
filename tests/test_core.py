from patchpilot.core import analyze, render_brief, plan


def test_analyze_finds_keywords_and_paths():
    result = analyze('TypeError in src/api.py when parsing empty payload')
    assert result.root_cause == 'runtime type mismatch'
    assert 'src/api.py' in result.files


def test_plan_has_four_steps():
    result = analyze('ValueError on empty input')
    assert len(plan(result)) == 4


def test_render_brief_contains_heading():
    result = analyze('ImportError in module loader')
    brief = render_brief(result)
    assert brief.startswith('# PatchPilot brief')
