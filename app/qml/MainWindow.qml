import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: mainWindow
    width: 1200
    height: 800
    visible: true
    title: "BodyCoach"

    header: ToolBar {
        RowLayout {
            anchors.fill: parent
            
            ToolButton {
                text: "Home"
                onClicked: stackView.push(homePage)
            }
            
            ToolButton {
                text: "Athletes"
                onClicked: stackView.push(athleteView)
            }
            
            ToolButton {
                text: "Exercises"
                onClicked: stackView.push(exerciseLibrary)
            }
            
            ToolButton {
                text: "Plans"
                onClicked: stackView.push(planEditor)
            }
            
            Item { Layout.fillWidth: true }
            
            ToolButton {
                text: "Settings"
                onClicked: stackView.push(settingsPage)
            }
        }
    }

    StackView {
        id: stackView
        anchors.fill: parent
        
        initialItem: homePage
    }

    Component {
        id: homePage
        
        Item {
            anchors.fill: parent
            Text {
                anchors.centerIn: parent
                text: "Welcome to BodyCoach!"
                font.pixelSize: 24
            }
        }
    }

    Component {
        id: athleteView
        AthleteView {}
    }

    Component {
        id: exerciseLibrary
        ExerciseLibrary {}
    }

    Component {
        id: planEditor
        PlanEditor {}
    }

    Component {
        id: settingsPage
        Item {
            anchors.fill: parent
            Text {
                anchors.centerIn: parent
                text: "Settings Page"
            }
        }
    }
}