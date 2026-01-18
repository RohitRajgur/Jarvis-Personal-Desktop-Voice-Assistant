// Display Speak Function
$(document).ready(function () {
  eel.expose(DisplayMessage);
  function DisplayMessage(message) {
    $(".siri-message li:first").text(message);
    $(".siri-message").textillate("start");
  }

  //Display Hoood
  eel.expose(ShowHood);
  function ShowHood() {
    $("#oval").attr("hidden", false);
    $("#SiriWave").attr("hidden", true);
  }
});
