import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: exerciseRow
    height: 60
    color: "white"
    border.color: "lightgray"
    border.width: 1
    
    signal editRequested
    signal deleteRequested
    
    RowLayout {
        anchors.fill: parent
        anchors.margins: 10
        
        ColumnLayout {
            Layout.fillWidth: true
            
            Text {
                text: exerciseName
                font.bold: true
                font.pixelSize: 14
            }
            
            Text {
                text: exerciseCategory
                font.pixelSize: 12
                color: "gray"
            }
            
            Text {
                text: exerciseDescription
                font.pixelSize: 10
                elide: Text.ElideRight
                maximumLineCount: 1
            }
        }
        
        Row {
            spacing: 5
            
            Button {
                text: "Edit"
                onClicked: exerciseRow.editRequested()
            }
            
            Button {
                text: "Delete"
                onClicked: exerciseRow.deleteRequested()
            }
        }
    }
}