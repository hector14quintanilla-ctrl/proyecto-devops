pipeline {
    agent any
    stages {
        stage('Checkout') { steps { checkout scm } }
        stage('Build & Test') { steps { sh 'python3 -m py_compile manage_infrastructure.py' } }
        stage('Deploy (Docker)') { steps { sh 'python3 manage_infrastructure.py' } }
    }
}
