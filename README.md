# Jenkins Agent 2 Lab — Python Tests

Create a permanent Linux Jenkins agent labelled `agent-2` with Git and Python 3 installed.

Create a Pipeline job using **Pipeline script from SCM**:
- SCM: Git
- Repository: `https://github.com/mdaleem3/1.-jenkins-agent-2-lab.git`
- Branch: `*/main`
- Script path: `Jenkinsfile`

The pipeline checks out the repository on agent-2, runs three Python unit tests, writes build metadata, and archives `output/**`.

For a local test from the repository root:
```bash
chmod +x scripts/run-tests.sh
./scripts/run-tests.sh
```
