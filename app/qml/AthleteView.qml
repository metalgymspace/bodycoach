import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Item {
    anchors.fill: parent
    
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        
        RowLayout {
            Layout.fillWidth: true
            
            TextField {
                id: searchField
                placeholderText: "Search athletes..."
                Layout.fillWidth: true
            }
            
            Button {
                text: "Add Athlete"
                onClicked: addAthleteDialog.open()
            }
        }
        
        ListView {
            id: athleteList
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 5
            model: athleteModel  // This would be provided from Python
            
            delegate: AthleteCard {
                athleteName: model.name
                athleteInfo: model.info
                width: ListView.view.width - 10
                
                onClicked: {
                    // Navigate to athlete details
                    console.log("Selected athlete: " + model.name)
                }
            }
        }
    }
    
    // Dialog for adding new athletes
    Dialog {
        id: addAthleteDialog
        title: "Add New Athlete"
        standardButtons: Dialog.Ok | Dialog.Cancel
        modal: true
        
        GridLayout {
            columns: 2
            anchors.fill: parent
            
            Label { text: "Name:" }
            TextField { id: nameField }
            
            Label { text: "Age:" }
            SpinBox { id: ageField }
            
            Label { text: "Weight (kg):" }
            SpinBox { id: weightField }
        }
    }
}