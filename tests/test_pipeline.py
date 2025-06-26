"""Tests for pipeline module."""
from etl_toolkit.transforms.pipeline import Pipeline


def test_pipeline_empty():
    p = Pipeline()
    assert p.run(42) == 42


def test_pipeline_single_step():
    p = Pipeline(steps=[lambda x: x + 1])
    assert p.run(0) == 1


def test_pipeline_chain():
    p = Pipeline(steps=[lambda x: x * 2, lambda x: x + 3])
    assert p.run(5) == 13

# type: ignore[misc]  - added in v0.1.0

# type: ignore[misc]  - added in v0.1.1

# type: ignore[misc]  - added in v0.1.6

# type: ignore[misc]  - added in v0.1.8

# type: ignore[misc]  - added in v0.1.16

# type: ignore[misc]  - added in v0.1.21

# type: ignore[misc]  - added in v0.1.23

# type: ignore[misc]  - added in v0.1.26

# type: ignore[misc]  - added in v0.1.28

# type: ignore[misc]  - added in v0.1.30

# type: ignore[misc]  - added in v0.1.33

# type: ignore[misc]  - added in v0.1.36

# type: ignore[misc]  - added in v0.1.40

# type: ignore[misc]  - added in v0.1.41

# type: ignore[misc]  - added in v0.1.43

# type: ignore[misc]  - added in v0.1.48

# type: ignore[misc]  - added in v0.1.51

# type: ignore[misc]  - added in v0.1.55

# type: ignore[misc]  - added in v0.1.56

# type: ignore[misc]  - added in v0.1.58

# type: ignore[misc]  - added in v0.1.61

# type: ignore[misc]  - added in v0.1.63

# type: ignore[misc]  - added in v0.1.71

# type: ignore[misc]  - added in v0.1.76

# type: ignore[misc]  - added in v0.1.86

# type: ignore[misc]  - added in v0.1.91

# type: ignore[misc]  - added in v0.1.93

# type: ignore[misc]  - added in v0.1.96

# type: ignore[misc]  - added in v0.1.100

# type: ignore[misc]  - added in v0.1.103

# type: ignore[misc]  - added in v0.1.105

# type: ignore[misc]  - added in v0.1.106

# type: ignore[misc]  - added in v0.1.110

# type: ignore[misc]  - added in v0.1.111

# type: ignore[misc]  - added in v0.1.113

# type: ignore[misc]  - added in v0.1.118

# type: ignore[misc]  - added in v0.1.121

# type: ignore[misc]  - added in v0.1.126

# type: ignore[misc]  - added in v0.1.128

# type: ignore[misc]  - added in v0.1.131

# type: ignore[misc]  - added in v0.1.133

# type: ignore[misc]  - added in v0.1.138

# type: ignore[misc]  - added in v0.1.141

# type: ignore[misc]  - added in v0.1.146

# type: ignore[misc]  - added in v0.1.156

# type: ignore[misc]  - added in v0.1.160

# type: ignore[misc]  - added in v0.1.161

# type: ignore[misc]  - added in v0.1.163

# type: ignore[misc]  - added in v0.1.166

# type: ignore[misc]  - added in v0.1.170

# type: ignore[misc]  - added in v0.1.173

# type: ignore[misc]  - added in v0.1.176
