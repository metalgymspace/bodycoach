import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: athleteCard
    height: 80
    color: "white"
    border.color: "lightgray"
    border.width: 1
    radius: 5
    
    signal clicked
    
    RowLayout {
        anchors.fill: parent
        anchors.margins: 10
        
        Rectangle {
            width: 60
            height: 60
            color: "lightblue"
            radius: 30
            
            Text {
                anchors.centerIn: parent
                text: athleteName.charAt(0).toUpperCase()
                font.bold: true
                font.pixelSize: 20
            }
        }
        
        ColumnLayout {
            Layout.fillWidth: true
            
            Text {
                text: athleteName
                font.bold: true
                font.pixelSize: 16
            }
            
            Text {
                text: athleteInfo
                font.pixelSize: 12
                color: "gray"
            }
        }
        
        Button {
            text: "Details"
            onClicked: athleteCard.clicked()
        }
    }
    
    MouseArea {
        anchors.fill: parent
        onClicked: athleteCard.clicked()
    }
}