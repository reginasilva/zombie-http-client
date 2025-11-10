import http from "k6/http";
import { check, sleep } from "k6";

export default function () {
    let res = http.get("http://localhost:8000/home");
    
    check(res, {
        "status is 200 or 504": (r) => r.status === 200 || r.status === 504,
    });

    sleep(0.1);
}