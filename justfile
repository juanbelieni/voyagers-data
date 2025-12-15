unzip:
  unzip -o raw/VG1TRAJ_1DAY_1977_2005.TAB.zip -d raw/VG1
  unzip -o raw/VG2TRAJ_1DAY_1977_2005.TAB.zip -d raw/VG2

process:
  @mkdir -p data/
  python src/process.py raw/VG1/VG1TRAJ_1DAY_1977_2005.TAB data/VG1.csv
  python src/process.py raw/VG2/VG2TRAJ_1DAY_1977_2005.TAB data/VG2.csv
