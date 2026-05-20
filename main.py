from sequential.sequential_download import run_sequential
from threading_version.threading_download import run_threading

print("\nSEQUENCIAL")
run_sequential(10)

print("\nTHREADING")
run_threading(10)