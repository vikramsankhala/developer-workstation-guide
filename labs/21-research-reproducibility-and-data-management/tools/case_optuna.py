import optuna
optuna.logging.set_verbosity(optuna.logging.WARNING)
s=optuna.create_study(sampler=optuna.samplers.TPESampler(seed=1))
s.optimize(lambda t:(t.suggest_float("x",0,1)-0.3)**2, n_trials=60)
print(round(s.best_params["x"],1))
