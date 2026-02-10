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
                placeholderText: "Search exercises..."
                Layout.fillWidth: true
            }
            
            ComboBox {
                id: categoryFilter
                model: ["All", "Strength", "Cardio", "Flexibility", "Core"]
            }
            
            Button {
                text: "Add Exercise"
                onClicked: addExerciseDialog.open()
            }
        }
        
        ListView {
            id: exerciseList
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 5
            model: exerciseModel  // This would be provided from Python
            
            delegate: ExerciseRow {
                exerciseName: model.name
                exerciseCategory: model.category
                exerciseDescription: model.description
                width: ListView.view.width - 10
                
                onEditRequested: {
                    // Edit exercise
                    console.log("Editing exercise: " + model.name)
                }
                
                onDeleteRequested: {
                    // Delete exercise
                    console.log("Deleting exercise: " + model.name)
                }
            }
        }
    }
    
    // Dialog for adding new exercises
    Dialog {
        id: addExerciseDialog
        title: "Add New Exercise"
        standardButtons: Dialog.Ok | Dialog.Cancel
        modal: true
        
        GridLayout {
            columns: 2
            anchors.fill: parent
            
            Label { text: "Name:" }
            TextField { id: nameField }
            
            Label { text: "Category:" }
            ComboBox { id: categoryField; model: ["Strength", "Cardio", "Flexibility", "Core"] }
            
            Label { text: "Description:" }
            TextArea { id: descriptionField; Layout.columnSpan: 2; Layout.fillWidth: true; Layout.preferredHeight: 100 }
        }
    }
}