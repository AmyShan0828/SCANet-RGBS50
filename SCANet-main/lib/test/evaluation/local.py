import os
from lib.test.evaluation.environment import EnvSettings


def local_env_settings(env_num):
    settings = EnvSettings()
    settings.prj_dir = r'D:\光-声呐\RGB\SCANet-main (1)\SCANet-main'
    settings.result_plot_path = os.path.join(settings.prj_dir, 'output', 'test', 'result_plots')
    settings.results_path = os.path.join(settings.prj_dir, 'output', 'test', 'tracking_results')
    # The downloaded checkpoint archive has an extra nested "output" folder.
    settings.save_dir = os.path.join(settings.prj_dir, 'output', 'output')
    return settings
