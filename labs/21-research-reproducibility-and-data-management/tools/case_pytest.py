open("test_mark.py","w").write("import pytest\ndef grade(s):\n    if not 0<=s<=100: raise ValueError\n    return 'pass' if s>=40 else 'resit'\n@pytest.mark.parametrize('s,g',[(40,'pass'),(39,'resit')])\ndef test_b(s,g): assert grade(s)==g\ndef test_bad():\n    with pytest.raises(ValueError): grade(101)\n")
import pytest; print(int(pytest.main(["-q","-p","no:cacheprovider","test_mark.py"])))
