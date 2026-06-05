import glob
import json

from pathlib import Path
from jsonschema.validators import validator_for, validate

from ripping_guide_schema import RIPPING_GUIDE_SCHEMA

for file_path in glob.glob(f"{Path.home()}/dvd_ripping_guides/**/**/**/*.json"):
    with open(file_path) as file_handle:
        ripping_guide_dict = json.load(file_handle)

        validator_class = validator_for(RIPPING_GUIDE_SCHEMA)
        validator = validator_class(RIPPING_GUIDE_SCHEMA)
        if not validator.is_valid(instance=ripping_guide_dict):
            print('*'*80)
            print(file_path)
            print(ripping_guide_dict)
            print('ERROR: JSON did not adhere to Ripping Guide schema.')
            validate(instance=ripping_guide_dict, schema=RIPPING_GUIDE_SCHEMA)
