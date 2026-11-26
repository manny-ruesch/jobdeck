import os
import unittest

# Importer les fonctions à tester
from rjh.paths import home

class TestEnvFallback(unittest.TestCase):
    def test_home_prioritizes_jobdeck_over_rjh(self):
        # Tester que JOBDECK_HOME prend la priorité
        env = {
            "JOBDECK_HOME": "/tmp/jobdeck_test",
            "RJH_HOME": "/tmp/rjh_old"
        }
        res = home(environ=env)
        self.assertEqual(str(res), os.path.normpath(os.path.expanduser("/tmp/jobdeck_test")))

    def test_home_fallback_to_rjh(self):
        # Tester le fallback
        env = {
            "RJH_HOME": "/tmp/rjh_old"
        }
        res = home(environ=env)
        self.assertEqual(str(res), os.path.normpath(os.path.expanduser("/tmp/rjh_old")))

    def test_config_active_home(self):
        import importlib
        import config
        
        # Test 1: JOBDECK_HOME
        os.environ["JOBDECK_HOME"] = "/tmp/jobdeck_config"
        os.environ["RJH_HOME"] = "/tmp/rjh_config"
        importlib.reload(config)
        self.assertEqual(str(config.ACTIVE_HOME), os.path.normpath(os.path.expanduser("/tmp/jobdeck_config")))
        
        # Test 2: RJH_HOME (fallback)
        del os.environ["JOBDECK_HOME"]
        importlib.reload(config)
        self.assertEqual(str(config.ACTIVE_HOME), os.path.normpath(os.path.expanduser("/tmp/rjh_config")))
        
        # Cleanup
        del os.environ["RJH_HOME"]
