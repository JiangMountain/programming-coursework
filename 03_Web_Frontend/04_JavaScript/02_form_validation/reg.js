function setYellow(o) {
    o.style.backgroundColor = "yellow";
}
function setWhite(o) {
    o.style.backgroundColor = "#ffffff";
}
function changeCity() {
    var sel = document.getElementById("selCity");
    var otherBox = document.getElementById("otherBox");
    otherBox.style.display = sel.value === "other" ? "inline" : "none";
}
function checkNameKey(e) {
    if (!/^[a-zA-Z0-9]$/.test(e.key)) {
        e.preventDefault();
    }
}
function checkReg() {
    var username = document.getElementById("username").value.trim();
    var pwd = document.getElementById("pwd").value;
    var repwd = document.getElementById("repwd").value;
    var email = document.getElementById("email").value.trim();

    if (username.length < 6) {
        alert("用户名长度不能小于6");
        return false;
    }
    if (pwd !== repwd && !confirm("两次密码不一致，是否继续？")) {
        return false;
    }
    if (email.indexOf("@") === -1) {
        alert("邮箱必须包含@");
        return false;
    }
    return true;
}
function clearInfo() {
    return confirm("确定清空所有输入？");
}