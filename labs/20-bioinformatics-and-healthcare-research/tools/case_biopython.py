from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction
s=Seq("ATGGCCATTGTAATGGGCCGCTGA"); print(s.translate(to_stop=True), round(gc_fraction(s),2))
