---
title: Lên rồi lại xuống
form: 2
quote: "Ném lên bảy cái, rơi xuống sáu cái. Từ đó tôi không nhìn trần nhà nữa."
by: "Bác đầu bếp, sau hôm chủ nhật ăn bánh rán"
---

Cái bánh đầu tiên là để tập. Bây giờ bánh vẫn còn dính trên trần nhà. Đến cái thứ hai, Oliver tung nhẹ tay hơn. Bánh rời chảo, lật một vòng trên không rồi rơi trúng chảo, mặt vàng quay lên. Cậu khoái chí tuyên bố: suốt một giây từ chảo về chảo, cái bánh lúc nào cũng đang bay, không đứng yên lấy một lần. Alice đang cầm đĩa đứng chờ. Cô bé bảo có một lần. "Đứng yên thì nó phải ở trên kia chứ," Oliver nói và chỉ cái nĩa lên trần.

Có thứ gì lúc nào cũng đang bay mà vẫn có lúc đứng yên không?

## Khoảnh khắc trên cao nhất

Bánh đã ở trên không thì chỉ còn trái đất kéo xuống. (Không khí cản rất ít nên ta bỏ qua.) Lúc rời chảo, bánh bay lên $5$ mét một giây. Trái đất làm bánh chậm lại, cứ mỗi phần mười giây thì vận tốc bớt đi $1$ mét một giây. Ta đo độ cao $h$ kể từ mặt chảo. Sau $t$ giây, bánh ở độ cao $h(t)=5t-5t^2$ mét. Vận tốc là đạo hàm, $h'(t)=5-10t$. Vận tốc này tính theo chiều lên, nên khi bánh rơi thì vận tốc âm.

| Thời gian (giây) | 0 | 0,2 | 0,4 | 0,5 | 0,6 | 0,8 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Độ cao (mét) | 0 | 0,80 | 1,20 | **1,25** | 1,20 | 0,80 | 0 |
| Vận tốc (mét một giây) | 5 | 3 | 1 | **0** | −1 | −3 | −5 |

![Hình 1. Cái bánh và vận tốc của bánh tại bảy thời điểm. Càng gần chỗ cao nhất mũi tên càng ngắn, qua chỗ ấy thì mũi tên quay đầu.](figs/01-vi.svg)

Tại thời điểm $0{,}5$ giây, vận tốc bằng $0$. Vậy là Alice đúng. Nhưng Oliver cũng không sai hẳn, vì đứng yên tại một thời điểm chưa phải là ở lại. Một thời điểm không dài chút nào. Trước lúc lên tới chỗ cao nhất một phần mười giây, bánh còn thấp hơn năm xentimét, và sau đó một phần mười giây cũng thế. Bánh chẳng nghỉ trên ấy được tí nào. Chỉ có một lần vận tốc của bánh bằng $0$, và phải qua con số ấy thì mới từ bay lên đổi thành rơi xuống được.

::: {.verse}
**Lời cái bánh**

| "Tôi bay một mạch lên trời,
| Rồi quay trở xuống, nào ngơi phút nào."
| Bánh ơi, ở tít trên cao,
| Hết lên, chưa xuống, lúc nào, nhớ chưa?
| Là khi vận tốc bánh vừa
| Bằng không một thoáng, đã đưa xuống rồi.
| Bánh nghe, bánh chẳng trả lời,
| Về nằm giữa chảo, phơi phơi mặt vàng.
:::

## Không ai nhìn thấy con mèo

Với cái bánh thì ta có công thức, mà đã có công thức thì ai cũng tìm ra được thời điểm ấy. Cái bánh thứ ba lại có kẻ hâm mộ. Mèo Euclid đang ngồi trên bàn bếp, cách sàn đúng một mét, thấy bánh bay ngang liền nhảy theo, chui tọt vào rèm cửa. Trong nếp rèm xảy ra chuyện gì thì không ai thấy, chỉ nghe sột soạt. Bốn giây sau mèo ta từ trong rèm bước ra, ngồi lại trên bàn, cách sàn đúng một mét, vẻ mặt như chưa hề đi đâu.

Có thời điểm nào độ cao của mèo không tăng mà cũng không giảm không? Ta chẳng có công thức nào, chỉ biết lúc đầu và lúc cuối. Thế mà đủ. Hãy tìm chỗ cao nhất của chuyến đi.

Chỗ ấy chắc chắn có, vì độ cao của một con mèo không nhảy cóc, và bốn giây này tính cả lúc đầu lẫn lúc cuối. Đó là định lý giá trị lớn nhất và nhỏ nhất của Chương 6. Bây giờ chia ra ba trường hợp:

- **Có lúc mèo ở cao hơn mặt bàn.** Khi ấy chỗ cao nhất cao hơn một mét. Lúc đầu và lúc cuối mèo đều ở đúng một mét, nên chỗ cao nhất phải nằm ở giữa. Đó là một cái đỉnh, bước sang bên nào cũng được, và định lý Fermat ở truyện trước nói: độ dốc bằng $0$.
- **Mèo không lúc nào cao hơn, nhưng có lúc thấp hơn.** Ta lấy chỗ thấp nhất. Chỗ này cũng không nằm ở hai đầu, nên độ dốc ở đó cũng bằng $0$.
- **Không cao hơn mà cũng không thấp hơn.** Thế thì mèo ở nguyên độ cao một mét suốt bốn giây, và thời điểm nào độ cao cũng đứng yên.

Không có trường hợp thứ tư. Trường hợp nào thì ở giữa hai đầu cũng có chỗ độ dốc bằng $0$.

![Hình 2. Ba chuyến đi từ một mét về lại một mét. Chuyến nào cũng có một chỗ nằm ngang ở giữa.](figs/02-vi.svg)

Lập luận này không dành riêng cho mèo. Với hàm số $f$ trên quãng thời gian từ $a$ đến $b$, ta chỉ dùng ba điều: $f$ không có chỗ nhảy, có độ dốc tại mỗi điểm bên trong, và $f(a)=f(b)$. Khi đó có một điểm $c$ nằm giữa $a$ và $b$ mà $f'(c)=0$. Đây là **định lý Rolle**.

## Điều định lý không nói

Alice muốn xem định lý ấy chạy thử. Chuyến đi của mèo thì không xem lại được, nên cô bé tự nghĩ ra một chuyến đi hợp với hai đầu, có công thức độ cao hẳn hoi: $f(t)=1+\frac15t(t-2{,}6)(t-4)$ mét. Tại $t=0$ và $t=4$ có một thừa số bằng $0$, nên ở cả hai đầu độ cao đều là $1$.

| Giây thứ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Độ cao của mèo (mét) | 1 | 1,96 | 1,48 | 0,76 | 1 |

Trong chuyến đi này mèo leo lên, tuột xuống quá mép bàn, rồi lại leo lên. Nhân ra thì độ cao là $1+\frac15(t^3-6{,}6t^2+10{,}4t)$. Vậy độ dốc là $\frac15(3t^2-13{,}2t+10{,}4)$ và bằng $0$ hai lần, vào khoảng giây $1{,}03$ và giây $3{,}37$. Định lý chỉ hứa là có ít nhất một thời điểm. Có mấy thời điểm, vào lúc nào, định lý đều không nói.

![Hình 3. Chuyến đi do Alice nghĩ ra. Có hai thời điểm mà độ dốc bằng 0, một ở chỗ cao nhất và một ở chỗ thấp nhất.](figs/03-vi.svg)

Đọc ngược lại cũng không được. Cái xe gặp đèn đỏ thì dừng, đèn xanh lại đi tiếp. Có một lúc vận tốc của xe bằng $0$, mà xe có quay về chỗ cũ bao giờ đâu. Thấy một chỗ nằm ngang chưa đủ để kết luận là đã trở về.

## Quả bóng và cái đồng hồ

Định lý Rolle có ba điều kiện, và thiếu điều nào cũng không được. Oliver đi tìm những thứ vi phạm từng điều một.

Cậu ném quả bóng cao su xuống sàn với vận tốc bốn mét một giây rồi bắt lại ở đúng độ cao lúc bóng rời tay. Lúc rơi bóng chỉ nhanh lên, từ $4$ đến $6$ mét một giây. Ta tính vận tốc theo chiều lên, nên đó là các số từ $-4$ đến $-6$. Lúc nảy lên bóng chậm dần, từ $6$ còn $4$. Giữa chừng không lúc nào vận tốc bằng $0$. Ngay tại mặt sàn, vận tốc đổi phắt từ $-6$ sang $6$, và ở đúng thời điểm ấy không có vận tốc nào cả: đường cong độ cao có một góc nhọn. Điều kiện "có độ dốc tại mỗi điểm bên trong" bị vi phạm. Chỉ một điểm không có độ dốc là đủ hỏng.

Đồng hồ ở nhà ga hiện số giờ tính từ nửa đêm. Con số tăng đều, mỗi giờ một đơn vị, và đến nửa đêm thì từ gần $24$ rơi về $0$. Vậy đầu ngày và cuối ngày đồng hồ hiện cùng một số, mà ở giữa chẳng lúc nào đứng yên. Đổi lại, đồng hồ này có một chỗ nhảy.

![Hình 4. Quả bóng trở về độ cao cũ mà không lúc nào nằm ngang. Đồng hồ trở về số cũ mà cũng không lúc nào nằm ngang. Vòng tròn rỗng ở 24 là con số đồng hồ không bao giờ hiện, chấm đặc bên dưới là con số hiện ra thật.](figs/04-vi.svg)

| | Hai đầu bằng nhau | Liền một mạch | Có độ dốc tại mỗi điểm bên trong | Có điểm bên trong với độ dốc 0 |
|---|---|---|---|---|
| Bánh thứ hai | có | có | có | có, một |
| Mèo | có | có | có | có, hai |
| Quả bóng | có | có | **không** | không |
| Đồng hồ | có | **không** | có | không |
| Bánh thứ nhất | **không** | có | có | không hứa gì |

Ở dòng cuối ta dừng đồng hồ ngay trước lúc bánh chạm trần. Đến tận lúc ấy bánh vẫn còn đang bay lên.

## Đếm mà không cần tìm

Định lý cứ giấu chỗ như thế thì dùng để làm gì? Để biết chắc rằng có những thứ không hề tồn tại. Oliver muốn tìm một số mà cộng với lũy thừa bậc năm của chính số ấy thì được $1$, tức là $x^5+x=1$. Cậu không biết công thức nào cho số này. Đặt $f(x)=x^5+x-1$. Tại $0$ hàm số bằng $-1$, tại $1$ bằng $1$. Hàm số không có chỗ nhảy, nên ở giữa phải có chỗ bằng $0$. Đó là định lý giá trị trung gian của Chương 6. Máy tính tìm ra chỗ ấy, vào khoảng $0{,}7549$.

Nhưng còn số nào khác không? Có phải tìm cả trong các số âm, rồi cả những số lớn hơn một triệu không? Giả sử có hai số như thế. Tại cả hai số đường cong đều ở độ cao $0$, nên ở đâu đó giữa hai số đường cong phải nằm ngang. Nhưng độ dốc là $f'(x)=5x^4+1$. Lũy thừa bậc bốn không bao giờ âm, nên độ dốc ở đâu cũng ít nhất là $1$. Không có chỗ nằm ngang thì cũng không có hai số. Oliver được nghỉ tay.

![Hình 5. Bên trái là đường cong không có chỗ nằm ngang, nên chỉ gặp độ cao 0 một lần. Bên phải là đường cong gặp độ cao 0 ba lần, và giữa hai lần gặp liền nhau luôn có một chỗ nằm ngang.](figs/05-vi.svg)

Điều này đúng với mọi đường cong mà chỗ nào cũng có độ dốc: giữa hai chỗ đường cong bằng $0$ có một chỗ độ dốc bằng $0$. Đường cong bằng $0$ tại ba chỗ thì có ít nhất hai chỗ nằm ngang. Máy tính đi tìm nghiệm của một phương trình dùng được điều này: biết trước có nhiều nhất mấy nghiệm thì cũng biết lúc nào được dừng.

## Con đường đã đi

![Hình 6. Từ cái bánh rán đến con số mà Oliver không phải tìm nữa.](figs/06-vi.svg)

Bốn giờ kém mười lăm, cái bánh thứ nhất cũng trở về. Bánh bong khỏi trần, lật một vòng rồi rơi trúng chảo. Việc này định lý Rolle không chịu trách nhiệm, vì trên kia bánh đã bị trần nhà chặn lại đánh bẹp một cái. Nhưng lần này Oliver nhận ngay, không cãi câu nào, rằng dọc đường bánh có đứng yên.

::: {.verse}
**Ông Rolle cần gì**

| Đầu và cuối cao bằng,
| Dọc đường không nhảy cóc,
| Mỗi điểm nằm bên trong
| Đều có một độ dốc.
|
| Thế thì phải có chỗ
| Nằm ngang như mặt sàn.
| Hỏi ông rằng: "Chỗ nào?"
| Ông nhún vai, cười khan.
|
| Có khi hai, ba chỗ,
| Ông cũng chẳng mách đâu.
| Chỉ hứa là có một,
| Miễn hai đầu bằng nhau.
:::

Thế nếu lúc cuối không cao bằng lúc đầu? Khi ấy chẳng chỗ nào buộc phải nằm ngang. Nhưng hai đầu hẳn vẫn nói được điều gì đó về những độ dốc ở giữa. Sáng thứ hai, bên cạnh cái bánh rán cuối cùng có một lá thư gửi Oliver. Trên thư có hai con dấu đóng cách nhau chín kilômét, và thư nói về một việc chẳng ai trông thấy.

## Bí mật toán học

> **Định lý Rolle.** Cho $f$ liên tục trên đoạn $[a;b]$ và khả vi trong khoảng $(a;b)$, với $a<b$ và $f(a)=f(b)$. Khi đó có một điểm $c$ thuộc $(a;b)$ sao cho $f'(c)=0$.
>
> **Đếm nghiệm.** Cho $f$ khả vi trên một khoảng. Giữa hai nghiệm khác nhau của $f$ có một nghiệm của $f'$. Nếu $f'$ không có nghiệm thì $f$ có nhiều nhất một nghiệm. Nếu $f$ có $n$ nghiệm thì $f'$ có ít nhất $n-1$ nghiệm.

Liên tục nghĩa là không có chỗ nhảy, khả vi nghĩa là có độ dốc, còn nghiệm là chỗ hàm số bằng $0$. Ngoặc vuông đòi hai đầu cũng không được có chỗ nhảy. Ngoặc tròn chỉ đòi độ dốc ở bên trong, vì ở hai đầu không ai cần đến. Định lý cho ít nhất một điểm $c$, và có thể còn nhiều hơn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Vận tốc $0$ tại một thời điểm | Cái bánh ở chỗ cao nhất | Biết rằng quay đầu chưa phải là ở lại |
| Định lý Rolle | Mèo trở về đúng độ cao mặt bàn | Từ hai đầu bằng nhau suy ra một chỗ nằm ngang |
| Chỗ cao nhất hoặc thấp nhất, rồi Fermat | Có một trong hai chỗ không nằm ở đầu mút | Hiểu vì sao định lý luôn đúng |
| Các điều kiện | Góc nhọn của quả bóng, cú rơi của đồng hồ | Biết lúc nào không được hứa gì |
| Không có chỗ nằm ngang thì có nhiều nhất một nghiệm | Oliver nghỉ tay | Đếm nghiệm mà không cần tìm nghiệm |

## Thử nghĩ xem

1. Đường cong $f(x)=x^2-6x+5$ bằng $0$ tại $1$ và tại $5$. Chỗ nằm ngang mà định lý Rolle hứa ở đâu?
2. Phương trình $x^3+2x+3=0$ có bao nhiêu nghiệm thực?
3. Đường cong $|x|$ có độ cao $1$ tại $-1$ và tại $1$. Ở đâu đường cong này nằm ngang?

::: {.answers}
**Lời giải.** 1. Độ dốc là $2x-6$, bằng $0$ tại $3$. Ở đây chỗ ấy nằm đúng chính giữa, nhưng định lý không hứa điều đó. 2. Đúng một nghiệm. Độ dốc $3x^2+2$ không bao giờ bằng $0$, nên có nhiều nhất một nghiệm, và $-1$ là nghiệm vì $-1-2+3=0$. 3. Không ở đâu cả. Bên trái độ dốc bằng $-1$, bên phải bằng $1$, còn tại $0$ thì không có độ dốc. Điều kiện có độ dốc tại mỗi điểm bên trong bị vi phạm tại $0$.
:::

## Ghi chú lịch sử

**Định lý của một người không tin giải tích.** Michel Rolle công bố định lý này năm 1691, trong một công trình chứng minh cho "phương pháp thác nước" của ông để giải phương trình. Từ một phương trình ông lập ra phương trình thứ hai, từ phương trình thứ hai lập ra phương trình thứ ba, và nghiệm của phương trình trước bị nghiệm của phương trình sau ngăn cách. Ngày nay ta gọi phương trình thứ hai là đạo hàm. Còn phép tính vô cùng bé mới ra đời hồi ấy thì ông gọi là một mớ ngụy biện khéo léo, và tin rằng phép tính ấy có thể dẫn đến sai lầm. Từ đó đến nay định lý đã đổi phe. Phần lớn sách giải tích dùng định lý Rolle để chứng minh định lý giá trị trung bình, và định lý vẫn đếm nghiệm như đã làm cho ông ngày trước.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Michel Rolle", MacTutor History of Mathematics Archive.*
