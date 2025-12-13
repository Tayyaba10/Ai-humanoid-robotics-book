---
sidebar_position: 2
---

# Chapter 2: Creating a ROS 2 Package

In the previous chapter, we ran pre-existing ROS 2 nodes. Now, it's time to learn how to create your own ROS 2 package from scratch. A **package** is the fundamental unit for organizing your ROS 2 code.

## What is a ROS 2 Package?

A package is a directory containing your source code, launch files, configuration, and a crucial manifest file called `package.xml`. ROS 2 uses a build system called `colcon` to build these packages. We will focus on Python packages, which are common and easy to work with.

A minimal Python-based ROS 2 package has the following structure:

```
my_first_package/
├── package.xml
├── setup.py
├── setup.cfg
└── my_first_package/
    ├── __init__.py
    ├── my_node.py
```

Let's break down these files:

- **`package.xml`**: This is the package manifest. It contains metadata like the package name, version, author, and dependencies.
- **`setup.py`**: This is the build script for the package. It tells `colcon` how to install your package and where to find its executable nodes.
- **`setup.cfg`**: This file specifies where to find the executable files for your package.
- **`my_first_package/my_node.py`**: This is where your actual ROS 2 node's source code resides. The directory name must match your package name.

## Creating a Package

ROS 2 provides a convenient tool to create a new package with the correct structure.

1.  Navigate to the `src` directory of your ROS 2 workspace. If you don't have one, create it: `mkdir -p ros2_ws/src` and `cd ros2_ws/src`.

2.  Run the package creation command:
    ```bash
    ros2 pkg create --build-type ament_python --node-name my_node my_first_package
    ```
    This command does a few things:
    - Creates a new directory named `my_first_package`.
    - Specifies the build type as `ament_python` for a Python package.
    - Creates a placeholder executable node named `my_node`.

## The `package.xml` File

Let's examine the generated `package.xml`:
```xml
<?xml version="1.0"?>
<package format="3">
  <name>my_first_package</name>
  <version>0.0.0</version>
  <description>TODO: Package description</description>
  <maintainer email="user@todo.todo">user</maintainer>
  <license>TODO: License declaration</license>

  <depend>rclpy</depend>

  <test_depend>ament_copyright</test_depend>
  <test_depend>ament_flake8</test_depend>
  <test_depend>ament_pep257</test_depend>
  <test_depend>python3-pytest</test_depend>
</package>
```
The most important tags are:
- `<name>`: The name of your package.
- `<version>`: The version number.
- `<description>`: A brief description of what the package does.
- `<maintainer>`: The person responsible for the package.
- `<license>`: The software license (e.g., Apache-2.0, MIT).
- `<depend>`: These are the package's dependencies. For a Python package, you will always have a dependency on `rclpy`, the ROS 2 Python client library.

## The `setup.py` File

The `setup.py` file is used to install the package. The `console_scripts` entry point is the most important part. It defines the command-line executables for your package.

```python
from setuptools import setup

package_name = 'my_first_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    # ... other boilerplate ...
    entry_points={
        'console_scripts': [
            'my_node = my_first_package.my_node:main',
        ],
    },
)
```
The line `'my_node = my_first_package.my_node:main'` means:
- Create a command-line script named `my_node`.
- When `my_node` is run, it should execute the `main` function from the `my_node.py` file inside the `my_first_package` module.

## Building and Running Your Package

1.  Navigate to the root of your workspace (`ros2_ws`).
2.  Run the build tool `colcon`:
    ```bash
    colcon build
    ```
    `colcon` will find all the packages in the `src` directory and build them.
3.  Source the setup files of your workspace to make the new package available in your environment:
    ```bash
    source install/setup.bash
    ```
4.  Now, you can run your new node!
    ```bash
    ros2 run my_first_package my_node
    ```

## Next Steps

You now have the foundational knowledge to create, build, and run your own ROS 2 packages. In the next module, we will apply these skills to start simulating a robot in a virtual world.