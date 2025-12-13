from Storage import load_media

def test_media_items_have_required_fields():
    data = load_media()
    for item in data.values():
        assert "name" in item
        assert "author" in item
        assert "category" in item