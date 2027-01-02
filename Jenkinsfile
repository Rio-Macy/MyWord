pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
        skipDefaultCheckout()
    }

    triggers {
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('拉取代码') {
            steps {
                checkout scm
            }
        }

        stage('安装依赖') {
            steps {
                sh '''#!/usr/bin/env bash
set -euxo pipefail
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
'''
            }
        }

        stage('代码检查') {
            steps {
                sh '''#!/usr/bin/env bash
set -euxo pipefail
. .venv/bin/activate
ruff check .
'''
            }
        }

        stage('单元测试') {
            steps {
                sh '''#!/usr/bin/env bash
set -euxo pipefail
. .venv/bin/activate
python -m pytest --junitxml=report.xml --cov=. --cov-report=xml
'''
            }
        }

        stage('构建产物') {
            steps {
                sh '''#!/usr/bin/env bash
set -euxo pipefail
. .venv/bin/activate
python -m build
'''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'report.xml'

            archiveArtifacts(
                artifacts: 'report.xml,coverage.xml,dist/*.whl',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'CI 全部通过'
        }

        failure {
            echo 'CI 失败，请查看第一个报错阶段'
        }
    }
}

        stage('代码检查') {
            steps {
                sh '''
                    . .venv/bin/activate
                    ruff check .
                '''
            }
        }

        stage('单元测试') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pytest \
                        --junitxml=report.xml \
                        --cov=. \
                        --cov-report=xml
                '''
            }
        }

        stage('构建产物') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m build
                '''
            }
        }
    } 
    post {
        always {
            junit allowEmptyResults: true, testResults: 'report.xml'

            archiveArtifacts(
                artifacts: 'report.xml,coverage.xml,dist/*.whl',
                allowEmptyArchive: true
            )
        }
        success {
            echo 'CI 全部通过'
        }
        failure {
            echo 'CI 失败，请查看第一个报错阶段'
        }
    }}

