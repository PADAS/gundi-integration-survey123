def test_type_description_defaults_to_the_portal_text():
    from app import settings

    assert settings.INTEGRATION_TYPE_DESCRIPTION == "hide-technology-card"
