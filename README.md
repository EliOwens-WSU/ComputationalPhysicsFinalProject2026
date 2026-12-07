# ComputationalPhysicsFinalProject2026
This is a repository created for my final project of the WSU course PHYS 730.
Planet Orbit Calculator

Concepts used: Kepler's third law, ellipse formula, eccentricity equation

Inputs: planet name, semi-major axis (in AU), semi-minor axis (in AU)
CSV file titled "planet_data", with first line "Planet, a_AU, b_AU"

Outputs: eccentricity, period of orbit, graph of orbit(s), animation of the orbit(s) taking period(s) into account

This project includes an example planet_data.csv file containing the data for the planets of our solar system. The values for the semi-major and semi-minor axes are taken from the wikipedia page "Semi-Major and Semi-Minor Axes."

This project also includes the code as both a regular python file and an interactive notebook.
Note that for planets with particularly long periods, they might not make a full orbit in the animation due to storage limitations. This can be seen when using the example when looking at the outer planets. The inner planets are all able to complete several orbits, while the outer ones do not.
