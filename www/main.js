$(document).ready(function () {
  $(".text").textillate({
    loop: true,
    sync: true,
    in: {
      effect: "bounceIn",
    },
    out: {
      effect: "bounce",
    },
  });

  // siri Config
  var siriWave = new SiriWave({
    container: document.getElementById("siri-container"),
    width: 800,
    height: 200,
    style: "ios9",
    amplitude: "1",
    speed: "0.30",
    autostart: true,
  });

  // siri-message animatior

  $(".siri-message").textillate({
    loop: true,
    sync: true,
    in: {
      effect: "fadeInUp",
      sync: true,
    },
    out: {
      effect: "fadeOutUp",
      sync: true,
    },
  });

  // Mic Button Click event
  $("#MicBtn").click(function () {
    eel.playAssistantSound();
    $("#oval").attr("hidden", true);
    $("#SiriWave").attr("hidden", false);
    eel.allCommands();
  });

  function doc_KeyUp(e) {
    if (e.key === "j" && e.metaKey) {
      eel.playAssistantSound();
      $("#oval").attr("hidden", true);
      $("#SiriWave").attr("hidden", false);
      eel.allCommands()();
    }
  }
  document.addEventListener("keyup", doc_KeyUp, false);
});
