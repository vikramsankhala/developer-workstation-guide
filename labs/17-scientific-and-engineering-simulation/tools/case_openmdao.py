import openmdao.api as om
p=om.Problem(); p.model.add_subsystem("c", om.ExecComp("f = 50*t + 4.0/t"), promotes=["*"])
p.driver=om.ScipyOptimizeDriver(); p.driver.options["disp"]=False
p.model.add_design_var("t",lower=0.01,upper=2); p.model.add_objective("f")
p.setup(); p.set_val("t",1.0); p.run_driver(); print(p.get_val("t").round(3))
