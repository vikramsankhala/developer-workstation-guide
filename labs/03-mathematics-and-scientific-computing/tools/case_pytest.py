open("test_rules.py","w").write("def slots_ok(n): return n <= 4\ndef test_ok(): assert slots_ok(4)\ndef test_over(): assert not slots_ok(5)\n")
import pytest
print("exit", int(pytest.main(["-q","-p","no:cacheprovider","test_rules.py"])))
