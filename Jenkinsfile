
pipeline {
    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v
                '''
            }
        }

        stage('Deploy Flask') {
            steps {
                sh '''
                    rsync -a --delete \
                      --exclude='.git' \
                      --exclude='.venv' \
                      --exclude='venv' \
                      ./ /opt/apps/flask_app/

                    python3 -m venv /opt/apps/flask_app/venv

                    /opt/apps/flask_app/venv/bin/pip install \
                      -r /opt/apps/flask_app/requirements.txt

                    sudo -n /usr/bin/systemctl restart flask-app
                '''
            }
        }

        stage('Health Check') {
            steps {
                sh '''
                    sleep 3
                    curl --fail http://127.0.0.1:5000/health
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask deployment successful!'
        }

        failure {
            echo 'Flask deployment failed!'
        }
    }
}
