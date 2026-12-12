# DevOps Lab

Small Python automation scripts built while learning Linux, Python, and monitoring basics.

## Scripts
| Script | What it does |
|---|---|
| `log_parser.py` | Counts ERROR/WARNING/INFO lines in a log file |
| `api_fetch.py` | Calls the GitHub API and saves the response as JSON |
| `file_organizer.py` | Sorts files in a folder into subfolders by extension |
| `disk_monitor.py` | Checks disk usage and warns above 80% |

## Setup
```bash
git clone https://github.com/ashtsiddhi/devops-lab.git
cd devops-lab
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python scripts/disk_monitor.py
python scripts/log_parser.py /var/log/syslog
python scripts/file_organizer.py ./test
```

## Roadmap
- [ ] Run disk_monitor with cron every 5 minutes and log the output
- [ ] Feed the log into log_parser (mini monitoring pipeline)
- [ ] Dockerize the scripts
- [ ] Add GitHub Actions CI
