pipeline {
    agent { label 'agent-2' }
    options { timestamps(); disableConcurrentBuilds() }
    stages {
        stage('Checkout and inspect') {
            steps {
                checkout scm
                sh 'pwd'
                sh 'find src tests scripts -maxdepth 2 -type f -print'
            }
        }
        stage('Python unit tests') {
            steps {
                sh '''
                    mkdir -p output
                    set -o pipefail
                    PYTHONPATH="$WORKSPACE/src" python3 -m unittest discover -s tests -v 2>&1 | tee output/test-results.txt
                '''
            }
        }
        stage('Build metadata') {
            steps {
                sh '''
                    {
                      echo "Project: Jenkins Agent 2 Python Test Lab"
                      echo "Job: ${JOB_NAME}"
                      echo "Build: ${BUILD_NUMBER}"
                      echo "Node: ${NODE_NAME}"
                      echo "Commit: ${GIT_COMMIT:-unknown}"
                      echo "Built at: $(date -Is)"
                    } > output/build-info.txt
                '''
            }
        }
    }
    post {
        always { archiveArtifacts artifacts: 'output/**', allowEmptyArchive: true }
    }
}
