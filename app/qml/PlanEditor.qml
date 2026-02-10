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
                placeholderText: "Search plans..."
                Layout.fillWidth: true
            }
            
            Button {
                text: "New Plan"
                onClicked: createPlanDialog.open()
            }
            
            Button {
                text: "Save Plan"
                onClicked: saveCurrentPlan()
            }
        }
        
        SplitView {
            orientation: Qt.Horizontal
            Layout.fillWidth: true
            Layout.fillHeight: true
            
            ListView {
                id: planList
                Layout.fillWidth: true
                Layout.minimumWidth: 200
                Layout.maximumWidth: 300
                model: planListModel  // This would be provided from Python
                
                delegate: Rectangle {
                    width: ListView.view.width
                    height: 40
                    color: ListView.isCurrentItem ? "lightblue" : "white"
                    
                    Text {
                        anchors.centerIn: parent
                        text: model.name
                    }
                    
                    MouseArea {
                        anchors.fill: parent
                        onClicked: {
                            ListView.view.currentIndex = index
                            loadPlan(model.id)
                        }
                    }
                }
            }
            
            ScrollView {
                Layout.fillWidth: true
                Layout.fillHeight: true
                
                Flickable {
                    anchors.fill: parent
                    contentWidth: planEditorContent.width
                    contentHeight: planEditorContent.height
                    
                    Column {
                        id: planEditorContent
                        width: parent.width
                        
                        // Plan details
                        GroupBox {
                            title: "Plan Details"
                            width: parent.width
                            
                            GridLayout {
                                columns: 2
                                anchors.fill: parent
                                
                                Label { text: "Plan Name:" }
                                TextField { id: planNameField }
                                
                                Label { text: "Duration:" }
                                SpinBox { id: durationField }
                            }
                        }
                        
                        // Exercises in plan
                        GroupBox {
                            title: "Exercises in Plan"
                            width: parent.width
                            
                            ListView {
                                id: exercisesInPlanList
                                width: parent.width
                                height: 300
                                model: currentPlanExercises  // This would be provided from Python
                                
                                delegate: Item {
                                    width: ListView.view.width
                                    height: 50
                                    
                                    RowLayout {
                                        anchors.fill: parent
                                        
                                        Text { text: model.exerciseName }
                                        Text { text: model.sets + "x" + model.reps }
                                        Item { Layout.fillWidth: true }
                                        Button {
                                            text: "Remove"
                                            onClicked: removeExerciseFromPlan(model.index)
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    // Dialog for creating new plans
    Dialog {
        id: createPlanDialog
        title: "Create New Plan"
        standardButtons: Dialog.Ok | Dialog.Cancel
        modal: true
        
        ColumnLayout {
            anchors.fill: parent
            
            Label { text: "Plan Name:" }
            TextField { id: newPlanNameField }
            
            Label { text: "Description:" }
            TextArea { id: newPlanDescriptionField; Layout.fillWidth: true; Layout.fillHeight: true }
        }
    }
}