# hsf-india-IIT-Hyderabad-Apr2026

Supporting materials for the HSF-India Scientific Computing Workshop at IIT Hyderabad held Aprl 27 - May 1 2026. Find out more here: https://indico.cern.ch/event/1649043/


## Course outline

The lessons are meant to build on each other:

1. `lesson-1-python` - Python basics for scientific work
2. `lesson-2-numpy` - NumPy arrays, broadcasting, and vectorization
3. `lesson-3-awkward` - Ragged and nested arrays
4. `lesson-4-scaling-jit` - JIT compilation with Numba and JAX
5. `lesson-5-scaling-distributed` - Scaling out with threads, processes, and Dask



<!-- ## Binderhub setup

[![Binder](https://binderhub.ssl-hep.org/badge_logo.svg)](https://binderhub.ssl-hep.org/v2/gh/research-software-collaborations/courses-hsf-india-Nov2025/python) -->


## Local setup

First, clone this repository:

```shell
git clone https://github.com/pfackeldey/HSF-India-Hyderabad-ScientificPython.git

cd HSF-India-Hyderabad-ScientificPython
```

Make sure you've [installed pixi](https://pixi.sh/latest/installation/) on your computer.

Then you can install the environment and start a local JupyterLab session with:

```shell
pixi run start
```
