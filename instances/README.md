# Large-scale instances

The release asset `large-scale-instances-v0.1.0.zip` contains 36 instances, with 12 each at 100, 200 and 400 customers. [catalog.csv](catalog.csv) identifies the instances and their upstream benchmark files. Each instance directory contains product demands, fleet availability, dispatch costs, compatibility rules, arc travel costs and exposure coefficients. Use `candidate_count` in `vehicles.csv` for the fleet used in the comparison.

To restore customer coordinates, original demands, service times and preferred windows:

1. Extract the release ZIP. Download the three original benchmark ZIPs listed in [upstream.csv](upstream.csv) into a separate directory, keeping their filenames.
2. From the extracted `large-scale-instances` directory, run:

   ```sh
   python restore_nodes.py --archives PATH_TO_SOURCE_ZIPS --dataset .
   ```

The script uses the Python standard library and checks every reconstructed `nodes.csv` against the SHA-256 recorded for the experiment. The 100-customer instances use the [Solomon benchmarks](https://www.sintef.no/projectweb/top/vrptw/100-customers/). The 200- and 400-customer instances use the [Gehring–Homberger benchmarks](https://www.sintef.no/projectweb/top/vrptw/homberger-benchmark/).
