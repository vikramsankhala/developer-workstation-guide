from rocrate.rocrate import ROCrate
open("fig.txt","w").write("figure")
c=ROCrate(); c.name="Figure 3 package"; c.add_file("fig.txt"); c.write("crate")
import os; print(sorted(os.listdir("crate")))
