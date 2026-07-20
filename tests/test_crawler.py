from src.crawler import same_host

def test_same_host():
    assert same_host("https://a.com/x", "https://a.com/y")
    assert not same_host("https://a.com", "https://b.com")
