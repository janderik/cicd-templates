pipeline {
    agent any
    
    environment {
        VENV = 'venv'
    }
    
    stages {
        stage('Setup') {
            steps {
                sh 'python -m venv ${VENV}'
                sh '${VENV}/bin/pip install -r requirements.txt'
                sh '${VENV}/bin/pip install pytest pytest-cov'
            }
        }
        
        stage('Lint') {
            steps {
                sh '${VENV}/bin/pip install flake8'
                sh '${VENV}/bin/flake8 src/'
            }
        }
        
        stage('Test') {
            steps {
                sh '${VENV}/bin/pytest --cov=src tests/ -v'
            }
            
            post {
                always {
                    junit 'reports/*.xml'
                }
            }
        }
        
        stage('Build') {
            steps {
                sh 'echo "Build step placeholder"'
            }
        }
        
        stage('Deploy') {
            when {
                branch 'main'
            }
            
            steps {
                sh 'echo "Deploy step placeholder"'
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
        success {
            echo 'Pipeline succeeded!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}
