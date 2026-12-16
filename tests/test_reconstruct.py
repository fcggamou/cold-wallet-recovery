def test_join():
    from recovery_tools.reconstruct import reconstruct
    assert reconstruct(["ab", "cd"]) == "abcd"
