from bokeh.plotting import figure, output_file, save
p=figure(x_axis_label="time (s)", y_axis_label="height (m)", tooltips=[("t","@x"),("h","@y")])
p.line(x=[0,1,2], y=[0,15.1,20.4]); output_file("h.html"); save(p); print("saved")
