---
title: Quấn dây quanh nhà gỗ
form: 2
quote: "Tôi thích nhà tròn. Chẳng ai bắt mình ra đứng góc được."
by: "Con la Perhaps, bản dịch thoáng"
---

Ngôi nhà gỗ tròn cạnh tháp không có lấy một góc, kể cả một góc để dựng chổi. Bác Barsev, người dắt la, hay ngủ lại trong nhà ấy. Chiếc đòn gánh của bác đặt ngang qua giữa nhà thì vừa khít từ tường này sang tường kia. Vậy hôm nay chiếc đòn gánh sẽ là thước đo của chúng ta. Ngôi nhà rộng $1$, và tường cách tâm nhà $\frac12$. Đi hết một vòng thì bức tường dài bao nhiêu?

Oliver chẳng cần nhìn cũng biết: ba. Một để đi sang, một để đi về, và một cho phần cong. Hai người kia quấn dây của bác Barsev quanh tường rồi lấy đòn gánh đo sợi dây. Được ba đòn và một mẩu. Bác Barsev kéo mạnh hơn, mẩu ấy ngắn lại. Con la Perhaps của bác dựa lưng vào dây, mẩu ấy lại dài ra. Mẩu nào mới là mẩu đúng? Sợi dây không trả lời được. Alice nhớ đến bài 3.2: phải đo bằng những đoạn thẳng.

## Sợi dây bên trong

Cô bé cử Oliver vào nhà với sáu cái đinh và một cuộn dây mảnh. Cậu đóng đinh vào tường, cách đều nhau, rồi kéo dây căng từ đinh này sang đinh kia. Đứng ở giữa nhà nhìn ra sẽ thấy sáu tam giác bằng nhau. Mỗi tam giác có góc ở giữa là $360^\circ:6=60^\circ$ và hai cạnh dài $\frac12$. Thế thì cả ba cạnh bằng nhau, và mỗi đoạn dây dài $\frac12$. Sáu đoạn được đúng $3$.

"Ba nhé!" Oliver gọi qua cửa sổ. Cậu bảo mình đã nói đúng, về sợi dây.

Về bức tường thì cậu sai. Mỗi đoạn dây là một lối đi tắt, còn bức tường thì đi vòng. Cho nên tường dài hơn $3$.

Muốn dùng nhiều đinh hơn thì phải xét nửa tam giác. Hình 1 vẽ nó ở bên phải. Một đường kẻ từ tâm nhà cắt đôi một trong sáu tam giác, và mỗi nửa có một góc vuông. Góc ở tâm của nửa ấy là $30^\circ$, cạnh huyền là $\frac12$. Nửa đoạn dây vì thế dài $\frac12\sin30^\circ=\frac14$. Với $n$ cái đinh, góc ở tâm là $360^\circ:n$, và một nửa góc ấy là $\frac{180^\circ}n$. Khi đó nửa đoạn dây dài $\frac12\sin\frac{180^\circ}n$. Sợi dây có $2n$ nửa đoạn như vậy, nên cả sợi dài $n\cdot\sin\frac{180^\circ}n$.

## Sợi dây bên ngoài

Bây giờ cần một sợi dây chắc chắn quá dài. Bác Barsev đóng sáu cái cọc xuống đất quanh nhà, sao cho sợi dây kéo căng từ cọc này sang cọc kia vừa chạm vào tường ở chính giữa mỗi đoạn. Từ tâm nhà đến chỗ chạm là $\frac12$, và từ chỗ chạm men theo dây đến cọc là $\frac12\tan30^\circ$. Một đoạn vì thế dài $\tan30^\circ\approx0{,}5774$, và sáu đoạn dài $3{,}4641$.

![Hình 1. Bên trái là ngôi nhà nhìn từ trên, với sợi dây qua sáu cái đinh và sợi dây quanh sáu cái cọc. Bên phải là một phần sáu của nó, phóng to. Nửa đoạn dây trong và nửa đoạn dây ngoài ứng với cùng một góc 30°.](figs/01-vi.svg)

Sợi dây ngoài có thật sự dài hơn không? Nói "vì dây ở ngoài" thì chưa đủ, bởi một bức tường gấp khúc nhiều có thể dài hơn cả hàng rào bao quanh nó. Nhưng hãy nhìn xuống nền. Sợi dây của Oliver cắt nền nhà thành những tam giác, như cắt bánh. Gộp lại, chúng có diện tích bằng $\frac12$ nhân chiều cao nhân độ dài sợi dây. Bây giờ cứ thêm đinh mãi. Độ dài sợi dây tiến tới độ dài bức tường, vì bài 3.2 gọi đúng cái đó là độ dài. Chiều cao tiến tới $\frac12$. Dải nền giữa dây và tường mỏng đến đâu cũng được, nên các tam giác lấp dần hết nền nhà. Vì vậy diện tích nền nhà bằng $\frac12\cdot\frac12=\frac14$ lần độ dài bức tường.

Phần đất bên trong sợi dây ngoài gồm sáu tam giác có chiều cao $\frac12$. Diện tích của nó vì thế bằng $\frac14$ lần độ dài sợi dây ấy. Nền nhà nằm trong phần đất này và không lấp kín nó. Cho nên bức tường ngắn hơn sợi dây ngoài.

![Hình 2. Bên trái là nền nhà cắt thành lát, mỗi lát gần như một tam giác cao 1/2. Bên phải là phần đất trong sợi dây, gồm sáu tam giác thật sự, cũng cao 1/2.](figs/02-vi.svg)

Thế là bức tường bị kẹp giữa $3$ và $3{,}4641$. Oliver cũng bị kẹt, vì sợi dây chắn ngang cửa ra vào.

## Gấp đôi số cọc

Cậu hỏi chuyện này còn lâu không. "Đến khi hai sợi dây bằng nhau," bác Barsev đáp, nghe chẳng an ủi chút nào. Họ dùng mười hai cái đinh và mười hai cái cọc. Lần này cần $\sin15^\circ$ và $\tan15^\circ$, mà không ai mang theo. Nhưng có một quy tắc tính hai độ dài mới từ hai độ dài cũ, và chỉ cần một phép căn bậc hai. Gọi $a_n$ là độ dài dây trong khi có $n$ cái đinh, $b_n$ là độ dài dây ngoài khi có $n$ cái cọc.

$$b_{2n}=\frac{2\cdot a_n\cdot b_n}{a_n+b_n},\qquad a_{2n}=\sqrt{a_n\cdot b_{2n}}.$$

Quy tắc này lấy từ công thức góc chia đôi, và ở đây ta tạm tin nó. Với sáu góc, ta đã có $a_6=3$ và $b_6\approx3{,}4641$. Với mười hai góc, dây ngoài là $\frac{2\cdot3\cdot3{,}4641}{6{,}4641}\approx3{,}2154$, và dây trong là $\sqrt{3\cdot3{,}2154}\approx3{,}1058$. Họ cứ làm tiếp như vậy, Oliver lo dây trong, bác Barsev lo dây ngoài.

| Số góc | Dây trong | Dây ngoài | Khoảng hở |
|---:|---:|---:|---:|
| 6 | 3,0000 | 3,4641 | 0,4641 |
| 12 | 3,1058 | 3,2154 | 0,1096 |
| 24 | 3,1326 | 3,1597 | 0,0270 |
| 48 | 3,1394 | 3,1461 | 0,0067 |
| 96 | 3,1410 | 3,1427 | 0,0017 |

![Hình 3. Hai độ dài ứng với mỗi số góc. Bên phải cũng là chúng, từ 24 góc trở đi, kéo cao gấp 16 lần. Từ dưới lên và từ trên xuống, chúng khép dần về một con số.](figs/03-vi.svg)

Mỗi lần gấp đôi, khoảng hở chỉ còn khoảng một phần tư. Hai sợi dây không bao giờ bằng nhau, có một nghìn góc cũng không, vì dây trong lúc nào cũng cắt đi một chút, còn dây ngoài lúc nào cũng thò ra một chút. Nhưng chỉ có một con số đứng lọt giữa tất cả các cặp ấy. Đó là độ dài của bức tường, và nó được gọi là $\pi$. Gấp đôi thêm bốn lần nữa, đến $1536$ góc, thì cả hai độ dài đều bắt đầu bằng $3{,}14159$, nên $\pi$ cũng bắt đầu như thế. Chẳng ai phải đóng $1536$ cái đinh, chỉ cần tính theo quy tắc. Oliver được phép chui qua dưới dây để ra ngoài.

::: {.verse}
**Hai sợi dây**

| Dây trong đi tắt mọi bề,
|     Tường cong bao chỗ, chẳng hề đi theo.
| Dây ngoài sáu cọc vòng vèo,
|     Đi thừa ở góc, vì neo ngoài tường.
|
| Thêm đinh, thêm cọc bốn phương,
|     Dây trong dài nữa, ngoài nhường ngắn đi.
| Giữa hai sợi, lọt được gì?
|     Chỉ duy một số, tên thì gọi pi.
:::

## Sợi dây bậc thang

Ra đến ngoài, Oliver có một ý của riêng mình. Cậu căng dây thành hình vuông quanh nhà, bốn cái cọc, mỗi cạnh dài bằng chiếc đòn gánh. Sợi dây dài $4$. Rồi cậu ấn từng góc vào cho đến khi góc chạm tường. Lúc này dây có nhiều góc hơn, nhưng vẫn dài $4$, vì ấn vào chỉ làm các đoạn đổi thứ tự. Cậu lại ấn tiếp những góc mới, rồi những góc mới hơn nữa.

![Hình 4. Sợi dây dài 4, lúc chưa ấn, sau một lượt ấn và sau ba lượt. Nó sát tường đến đâu cũng được, mà độ dài vẫn là 4.](figs/04-vi.svg)

Cuối cùng sợi dây nằm sát tường đến nỗi một tờ giấy cũng không lách vào được. Vậy bức tường dài $4$ chăng? Alice nhìn vào một đoạn dây duy nhất. Nó chạy theo hướng bắc nam, hoặc theo hướng đông tây, mà bức tường thì hầu như chẳng ở đâu chạy theo hướng ấy. Sợi dây chỉ cho biết độ dài nếu các đoạn của nó cũng theo sát hướng của tường. Với $96$ cái cọc, không đoạn nào lệch hướng so với tường quá $180^\circ:96\approx1{,}9^\circ$. Ở dây bậc thang, một đoạn đi lên phía bắc thì đoạn kế tiếp đi sang phía tây, và ít nhất một trong hai đoạn lệch từ $45^\circ$ trở lên, dù bậc có nhỏ đến đâu. So với chính đoạn dây, chỗ sai vì thế vẫn lớn như cũ, và những chỗ sai nhỏ cộng lại thành $4-3{,}14159\approx0{,}86$.

## Đi bộ một vòng

Có một cách chẳng cần dây, và lại là cách của bài 3.2: cộng tốc độ lại. Con la đi dọc theo tường với đồng hồ $t$, và lúc $t$ nó ở $(\frac12\cos t;\ \frac12\sin t)$. Vận tốc là $(-\frac12\sin t;\ \frac12\cos t)$, và độ dài của nó lúc nào cũng là $\frac12$, vì $\sin^2t+\cos^2t=1$. Ở N1 Chương 16 ta đã thấy đồng hồ này cần đúng $2\pi$ để đi hết một vòng. Bức tường vì thế dài $\frac12\cdot2\pi=\pi$.

Đây không phải chuyện cũ nói lại. Ở N1, số $\pi$ chẳng dính dáng gì đến nhà gỗ. Cosin ở đó là một tổng vô hạn, $\cos t=1-\frac{t^2}2+\frac{t^4}{24}-\dots$, và $\pi$ là hai lần số dương đầu tiên làm cho tổng ấy bằng $0$. Đến bây giờ ta mới biết con số ấy và con số nằm giữa hai sợi dây là một.

## Góc là một độ dài

Trên đường tròn bán kính $1$ thì còn gọn hơn. Ở đó người đi $(\cos t;\ \sin t)$ có tốc độ $1$. Đồng hồ lúc này cũng chính là số mét, tức là tham số độ dài cung của bài 3.3. Đi hết góc $t$ là đi được độ dài $t$. Đo bằng **radian** thì một góc chính là độ dài cung của nó trên đường tròn bán kính $1$.

| Góc theo độ | 360 | 180 | 90 | 60 | khoảng 57,3 |
|---|---:|---:|---:|---:|---:|
| Độ dài cung, bán kính 1 | 6,283 | 3,142 | 1,571 | 1,047 | 1 |

Góc giữa hai mũi tên ở A1 cũng vậy. Hai mũi tên $(1;0)$ và $(0{,}6;\,0{,}8)$ có độ dài $1$ và tích vô hướng $0{,}6$. Góc giữa chúng có cosin bằng $0{,}6$, tức là khoảng $0{,}927$. Hãy đặt sợi dây dọc theo đường tròn từ đầu mũi tên này đến đầu mũi tên kia, theo lối ngắn hơn. Sợi dây dài khoảng $0{,}927$.

![Hình 5. Đường tròn bán kính 1. Cung nối hai đầu mũi tên dài đúng bằng số đo góc giữa chúng.](figs/05-vi.svg)

Còn trên đường tròn bán kính $r$? Ở đó ai cũng đi nhanh gấp $r$ lần. Cung ứng với góc $\theta$ vì thế dài $r\theta$, và cả vòng dài $2\pi r$. Chia cho bề rộng $2r$ thì luôn được $\pi$, cho nắp thùng cũng như cho tháp canh. Theo bài 3.4, đường tròn ấy có số cong $\frac1r$, và $\frac1r\cdot2\pi r=2\pi$. Ai đi hết một vòng thì cũng đã xoay đúng một vòng, dù đường tròn to hay nhỏ.

## Con đường đã đi

![Hình 6. Hai sợi dây kẹp lấy bức tường, tốc độ cho biết độ dài chính xác, rồi góc cũng hóa thành độ dài.](figs/06-vi.svg)

Bác Barsev treo cuộn dây lên yên và vác đòn gánh lên vai. "Tường tròn hay ở chỗ đó," bác nói. "Cứ rẽ mãi, rẽ đủ một vòng là về tới nhà." Oliver ngẫm nghĩ. Cậu đã đi nhiều con đường phải rẽ rất nhiều mà chẳng về đến nhà. Giả sử có người đưa cho bạn một con đường đã cắt thành từng đoạn, đoạn thì thẳng, đoạn thì cong. Nhìn các đoạn ấy, bạn có biết được con đường có dẫn về nhà không?

## Bí mật toán học

> **Độ dài của một cung.** Với $0\le\theta\le2\pi$, cung $(\cos t;\ \sin t)$, $0\le t\le\theta$, có độ dài $\theta$. Vì thế đường tròn bán kính $1$ dài $2\pi$, trong đó $\pi$ là hai lần số dương đầu tiên làm cho cosin bằng $0$.
>
> **Đường tròn bán kính $r$.** Cung ứng với góc $\theta$ dài $r\theta$, cả đường tròn dài $2\pi r$. Chia cho đường kính $2r$ thì được $\pi$, với mọi đường tròn.
>
> **Giữa hai sợi dây.** Với đường tròn đường kính $1$ và mọi $n\ge3$,
>
> $$n\sin\frac\pi n<\pi<n\tan\frac\pi n,$$
>
> và cả hai vế tiến về $\pi$ khi $n$ tăng.

Cách đọc các ký hiệu: $\theta$ là chữ cái Hy Lạp theta, ở đây là một góc đo bằng radian. Trong khung, $\frac\pi n$ chính là góc mà câu chuyện gọi là $\frac{180^\circ}n$, vì $180^\circ$ là $\pi$ radian. Vế trái là sợi dây bên trong có $n$ góc, vế phải là sợi dây bên ngoài.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dây trong | Đi tắt qua mỗi chỗ cong | Có một số chắc chắn quá nhỏ |
| Dây ngoài | Chạm tường ở giữa mỗi đoạn | Có một số chắc chắn quá lớn |
| Gấp đôi | Khoảng hở còn chừng một phần tư | Biết con số chính xác đến đâu |
| Dây bậc thang | Sát tường, nhưng sai hướng | So hướng trước khi so độ dài |
| Đi với tốc độ $1$ | Đồng hồ chỉ số mét | Đo góc như đo độ dài |
| $2\pi r$ | Nhanh gấp $r$ lần, trong cùng thời gian | Đo mọi đường tròn |

## Thử nghĩ xem

1. Một phần tư đường tròn bán kính $3$, từ $(3;0)$ đến $(0;3)$, dài bao nhiêu? Hãy so với đường thẳng nối hai điểm.
2. Dùng bốn cái đinh trong nhà và bốn cái cọc ngoài nhà. Khi ấy $\pi$ bị kẹp giữa hai số nào?
3. Bác Barsev buộc một sợi dây quanh nhà, ở đâu cũng cách tường $0{,}1$ đòn gánh. Nó dài hơn bức tường bao nhiêu? Nếu buộc quanh tháp canh, cũng cách tường $0{,}1$, thì nó dài hơn tường tháp bao nhiêu?

::: {.answers}
**Lời giải.** 1. Góc là $\frac\pi2$, nên cung dài $3\cdot\frac\pi2\approx4{,}71$. Đường thẳng dài $3\sqrt2\approx4{,}24$. 2. Ở trong, mỗi đoạn là $\sin45^\circ$, và sợi dây dài $4\sin45^\circ=2\sqrt2\approx2{,}83$. Ở ngoài là $4\tan45^\circ=4$. Vậy $2{,}83<\pi<4$. 3. Bán kính tăng $0{,}1$, nên độ dài tăng $2\pi\cdot0{,}1\approx0{,}63$. Với tháp canh cũng là $0{,}63$ ấy. Bán kính cũ bị triệt tiêu khi lấy hiệu.
:::

## Ghi chú lịch sử

**Chín mươi sáu góc.** Archimedes kẹp đường tròn giữa hai đa giác có $96$ cạnh, một ở trong và một ở ngoài. Kết quả nằm trong tác phẩm "Phép đo đường tròn" của ông: $\pi$ nằm giữa $3\frac{10}{71}$ và $3\frac17$. Ông không có cách viết số thập phân như ta, cũng không có công thức với sin và tang, nên phải tìm quy tắc gấp đôi chỉ bằng hình vẽ. Hãy so với hàng cuối của bảng trong truyện: $3\frac{10}{71}\approx3{,}1408$ nhỏ hơn $3{,}1410$ một chút, và $3\frac17\approx3{,}1429$ lớn hơn $3{,}1427$ một chút.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Archimedes of Syracuse" và "A history of Pi", MacTutor History of Mathematics Archive.*

**Ông thầy dạy đấu kiếm.** Ludolph van Ceulen (1540 đến 1610) dạy toán và dạy đấu kiếm. Ở Delft, thành phố giao cho ông một nhà thờ để mở trường đấu kiếm. Ông không đọc được tiếng Latin và tiếng Hy Lạp, phải nhờ bạn bè dịch giúp những sách quan trọng. Dùng đa giác có $2^{62}$ cạnh, ông tính được $35$ chữ số thập phân của $\pi$. Bia mộ của ông ở Leiden ghi hai con số, một số nhỏ hơn $\pi$ và một số lớn hơn. Tấm bia ấy đã thất lạc, và từ năm 2000 có một tấm bia mới ở đó. Ở Đức, suốt một thời gian dài $\pi$ được gọi là số Ludolph.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ludolph Van Ceulen", MacTutor History of Mathematics Archive.*
