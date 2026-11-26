def printBuildInformation() {
    echo "Application: Lab 022 Advanced Jenkins"
    echo "Build Number: ${env.BUILD_NUMBER}"
    echo "Workspace: ${env.WORKSPACE}"
}

pipeline {
    agent any

    options {
        timeout(time: 15, unit: 'MINUTES')
        timestamps()
    }

    parameters {
        choice(
            name: 'APP_ENV',
            choices: ['development', 'staging', 'production'],
            description: 'Select application environment'
        )

        string(
            name: 'APP_VERSION',
            defaultValue: '0.1.0',
            description: 'Enter semantic version'
        )

        booleanParam(
            name: 'RUN_EXTENDED_TESTS',
            defaultValue: false,
            description: 'Run additional tests'
        )

        booleanParam(
            name: 'REQUIRE_APPROVAL',
            defaultValue: false,
            description: 'Require manual deployment approval'
        )
    }

    environment {
        APP_NAME = 'Lab 022 Advanced Jenkins'
    }

    stages {

        stage('Initialize') {
            steps {
                echo "Starting ${APP_NAME}"
                echo "Environment: ${params.APP_ENV}"
                echo "Version: ${params.APP_VERSION}"

                script {
                    printBuildInformation()
                }
            }
        }

        stage('Checkout Source') {
            steps {
                checkout scm
            }
        }

        stage('Validate Version') {
            steps {
                script {
                    if (!(params.APP_VERSION ==~ /^\d+\.\d+\.\d+$/)) {
                        error("Invalid version. Use format like 1.0.0")
                    }
                }

                echo "Version validation successful."
            }
        }

        stage('Application Validation') {
            steps {
                sh '''
                    set -e
                    python3 --version
                    python3 -m py_compile src/app.py
                    bash -n scripts/build.sh
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '''
                    python3 -m unittest discover -s tests -v
                '''
            }
        }

        stage('Parallel Validation') {
            parallel {

                stage('Python Check') {
                    steps {
                        sh 'python3 --version'
                        echo 'Python validation completed.'
                    }
                }

                stage('Shell Check') {
                    steps {
                        sh 'bash -n scripts/build.sh'
                        echo 'Shell script validation completed.'
                    }
                }

                stage('Project Check') {
                    steps {
                        sh '''
                            test -f src/app.py
                            test -f tests/test_app.py
                            test -f README.md
                        '''
                        echo 'Project structure validation completed.'
                    }
                }
            }
        }

        stage('Extended Tests') {
            when {
                expression {
                    return params.RUN_EXTENDED_TESTS
                }
            }

            steps {
                echo 'Running extended tests...'

                retry(2) {
                    timeout(time: 1, unit: 'MINUTES') {
                        sh '''
                            python3 -m unittest discover -s tests -v
                        '''
                    }
                }
            }
        }

        stage('Build Application') {
            steps {
                sh '''
                    chmod +x scripts/build.sh
                    ./scripts/build.sh
                '''

                stash(
                    name: 'build-files',
                    includes: 'build/**,dist/**'
                )
            }
        }

        stage('Restore Build Artifacts') {
            steps {
                sh 'rm -rf build dist'
                unstash 'build-files'

                sh '''
                    echo "Restored build files:"
                    find build dist -type f
                '''
            }
        }

        stage('Deployment Approval') {
            when {
                expression {
                    return params.REQUIRE_APPROVAL
                }
            }

            steps {
                timeout(time: 2, unit: 'MINUTES') {
                    input(
                        message: "Approve deployment to ${params.APP_ENV}?",
                        ok: 'Approve'
                    )
                }
            }
        }

        stage('Deployment Simulation') {
            steps {
                echo "Starting deployment simulation..."

                sh '''
                    echo "Application: ${APP_NAME}"
                    echo "Environment: ${APP_ENV}"
                    echo "Version: ${APP_VERSION}"
                    echo "Deployment simulation completed."
                '''
            }
        }

        stage('Generate Build Report') {
            steps {
                sh '''
                    mkdir -p reports

                    {
                        echo "LAB 022 BUILD REPORT"
                        echo "Application: ${APP_NAME}"
                        echo "Environment: ${APP_ENV}"
                        echo "Version: ${APP_VERSION}"
                        echo "Build Number: ${BUILD_NUMBER}"
                        echo "Build Status: SUCCESS"
                    } > reports/build-report.txt

                    cat reports/build-report.txt
                '''
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check the Console Output.'
        }

        aborted {
            echo 'Pipeline was aborted.'
        }

        always {
            archiveArtifacts(
                artifacts: 'build/**,dist/**,reports/**',
                allowEmptyArchive: true
            )

            echo 'Pipeline execution finished.'
        }
    }
}
