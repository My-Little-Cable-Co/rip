from rip import Rip
import sys

specified_path = next(enumerate(sys.argv[1:]), None)

if specified_path is not None:
    specified_path = specified_path[1]

Rip().main(specified_path)
