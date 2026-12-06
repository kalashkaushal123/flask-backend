
pipeline {
    agent any

    triggers {
        githubPush()
    }

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    environment {
        DEPLOY_DIR = '/opt/apps/flask_app'
        SERVICE_NAME = 'flask-app'
    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Install Python Dependencies') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Test Flask Application') {
            steps {
                sh '''
                    python3 -m compileall -q .
                    test -f app.py
                    grep -q "gunicorn" requirements.txt
                '''
            }
        }

        stage('Deploy Flask Application') {
            steps {
                sh '''
                    rsync -a --delete \
                      --exclude='.git' \
                      --exclude='.venv' \
                      --exclude='venv' \
                      ./ "$DEPLOY_DIR/"

                    python3 -m venv "$DEPLOY_DIR/venv"

                    "$DEPLOY_DIR/venv/bin/pip" install \
                      --no-cache-dir -r "$DEPLOY_DIR/requirements.txt"

                    sudo -n /usr/bin/systemctl restart "$SERVICE_NAME"
                '''
            }
        }

        stage('Verify Flask Deployment') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        if curl -fsS http://127.0.0.1:5000/health; then
                            exit 0
                        fi
                        sleep 2
                    done

                    echo "Flask health check failed"
                    exit 1
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask application deployed successfully!'
        }

        failure {
            echo 'Flask deployment failed. Check the console output.'
        }
    }
}
