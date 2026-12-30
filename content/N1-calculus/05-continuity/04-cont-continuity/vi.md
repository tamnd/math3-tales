---
title: Nhích ở đây, nhích ở kia
form: 2
quote: "Người ta hứa với tôi là nước sẽ giữ ở mức bốn mươi. Chẳng ai nói cho tôi biết bốn mươi thì đứng yên tới cỡ nào."
by: "Chị vịt, theo chỗ mọi người hiểu được"
---

Chị vịt làm tổ ở mức bốn mươi mốt xen-ti-mét mà chẳng hỏi ý kiến ai. Cái tổ nằm giữa đám lau sậy ở cái ao cạnh trạm đo nước, còn nước ao đứng ở mức bốn mươi. Vậy là chị còn được đúng một xen-ti-mét.

Ao lấy nước sông qua một cửa cống, và cửa cống đóng mở bằng một bánh xe sắt có chia nấc. Ông Gelsoth có sẵn một bảng cho nó. Khi bánh xe ở nấc $x$, nước ao dừng ở mức $10\sqrt x$ xen-ti-mét.

| Bánh xe, tính bằng nấc | 0 | 1 | 4 | 16 | 25 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Nước ao, tính bằng cm | 0 | 10 | 20 | 40 | 50 | 100 |

![Hình 1. Cái ao cạnh trạm đo nước. Bánh xe ở nấc 16, nước ở mức 40, tổ vịt ở mức 41.](figs/01-vi.svg)

Thế thì bánh xe phải ở yên nấc $16$ cho tới khi trứng nở. Nhưng nước sông cứ đẩy vào cánh cống, sắt thì buổi trưa nóng lên, và trên đời chẳng bàn tay nào đặt được bánh xe vào đúng $16$. Với một chị vịt, đúng đến đâu thì gọi là đủ đúng?

## Bàn tay và mặt nước

Ý đầu tiên của Oliver là không cho mặt nước nhúc nhích một li nào. Cậu quay bánh xe tới chỗ cậu cho là $16$ rồi đo. Ông Gelsoth tinh mắt hơn, đọc trên bánh xe thấy $16{,}1$, còn nước thì ở khoảng $40{,}12$. Oliver làm lại. Lần nào bánh xe cũng lệch đi một chút, và nước cũng thế. Cậu đang đòi một thứ mà không cái ao nào cho được.

Cậu có thể đòi ít hơn. Bàn tay chỉ sai một chút thì mặt nước có chỉ sai một chút không? Chuyện này đem đánh cược được, giống những ván cược quanh sợi dây đồng. Ông Gelsoth ra một sai số cho mặt nước. Alice đáp bằng một khoảng cho bàn tay.

Nể chị vịt, ông ra $1$ xen-ti-mét. Nước được phép ở từ $39$ đến $41$. Bánh xe cho mức $39$ khi ở nấc $\frac{39^2}{100}=15{,}21$ và cho mức $41$ khi ở nấc $\frac{41^2}{100}=16{,}81$. Vậy bàn tay lệch không quá $0{,}79$ nấc là được. Rồi ông ra một mi-li-mét. Bây giờ nước phải ở giữa $39{,}9$ và $40{,}1$, bánh xe phải ở giữa $15{,}9201$ và $16{,}0801$, và Alice đáp $0{,}079$. Sai số nhỏ đi thì cô có khoảng nhỏ hơn, và chẳng bao giờ cô hết khoảng để đáp.

![Hình 2. Mực nước ao ứng với từng vị trí của bánh xe. Dải rộng 1 xen-ti-mét về mỗi phía của 40 được một khoảng quanh 16 lo liệu.](figs/02-vi.svg)

Đó chính là điều chị vịt cần. Hàm số $f$ **liên tục** tại $a$ nếu với mỗi sai số $\varepsilon$ quanh giá trị $f(a)$, ta tìm được một khoảng $\delta$ quanh $a$ mà trong đó mọi giá trị đều gần $f(a)$ đến mức ấy. Ở đây nhích một chút thì ở kia cũng chỉ nhích một chút, và cái chút ở kia được nói ra trước.

## Ba điều phải đúng

Vẫn là ván cược cũ, chỉ đổi hai chỗ. Con số ở giữa không còn là một số phải đi tìm. Nó là giá trị ngay tại chỗ đang xét. Và chính chỗ ấy thì được phép nhìn vào. Vậy liên tục đòi ba điều: có giá trị, có giới hạn, và hai số ấy là một.

$$\lim_{x\to a}f(x)=f(a)$$

Điều nào cũng có thể thiếu. Trên tờ giấy thứ Hai, sợi dây che mất giữa trưa, nên có giới hạn $240$ mà không có giá trị. Nếu coi vết mực cũ là giá trị thì có cả hai, $240$ và $318$, nhưng chúng không bằng nhau. Hôm thứ Sáu, khi cửa đập mở đúng trưa, nước vọt một phát từ $230$ lên $238$, và không có giới hạn nào.

![Hình 3. Ba tờ giấy thiếu một thứ gì đó lúc giữa trưa, và một tờ không thiếu gì.](figs/03-vi.svg)

Tờ thứ tư không thiếu gì. Đó là tờ giấy mà ông Gelsoth đã tháo sợi dây ra. Giá trị đứng đúng vào chỗ mà tất cả các giá trị quanh nó bảo phải đứng, và ở một chỗ như vậy đường cong liên tục.

::: {.verse}
**Điều kiện của chị vịt**

| Tôi đâu bắt nước nằm yên,
| Đã là sông phải lúc lên lúc chìm.
| Nhích chừng một đốt chân chim
| Thì tôi vẫn ngủ lim dim như thường.
|
| Cho sai mấy, nói tỏ tường,
| Rồi ra giữ bánh, chớ nhường tay ai.
| Chút này chút nọ chẳng nài,
| Chỉ lo cả chậu từ ngoài ập sang.
:::

## Vẫn bàn tay ấy, ở chỗ khác

Với chị vịt, bảng số là đủ. Nhưng Alice muốn có một quy tắc cho mọi sai số cùng một lúc. Cái khó là dấu căn. Cô làm với nó điều giáo sư Abel đã làm trên tờ giấy tính mảnh vườn, tức là nhân với tổng của hai căn:

$$\sqrt x-\sqrt a=\frac{x-a}{\sqrt x+\sqrt a}$$

Phần dưới ít nhất cũng bằng $\sqrt a$. Mực nước bằng mười lần căn, nên nó sai nhiều nhất là $\frac{10}{\sqrt a}$ lần chỗ sai của bàn tay. Ở nấc $16$, con số ấy là $2{,}5$ xen-ti-mét cho mỗi nấc. Khoảng $\delta=\dfrac{\varepsilon\sqrt a}{10}$ lần nào cũng thắng, ở mọi chỗ $a$ lớn hơn $0$. Với $1$ xen-ti-mét ở nấc $16$, quy tắc bảo $0{,}4$ nấc, khắt khe hơn con số $0{,}79$ tìm được lúc trước. Chẳng sao cả. Ván cược cần một khoảng đủ nhỏ, không ai bắt phải tìm khoảng lớn nhất.

| Bánh xe ở nấc | Nước ở mức | Quy tắc bảo | Khoảng lớn nhất |
|---:|---:|---:|---:|
| 100 | 100 cm | 1 | 1,99 |
| 16 | 40 cm | 0,4 | 0,79 |
| 1 | 10 cm | 0,1 | 0,19 |
| 0 | 0 cm | (không trả lời) | 0,01 |

Hãy nhìn cột thứ ba. Dòng nào sai số cũng là $1$ xen-ti-mét, mà mỗi dòng một khoảng khác nhau. Ở trên cao, một bàn tay cẩu thả cũng xong việc. Gần đáy, vẫn bàn tay ấy lại thô quá.

Dòng cuối cùng là do Oliver tìm ra, mà không phải trên giấy. Mùa thu người ta đóng cống, ao cạn, và cậu trèo xuống cào lá. Cống đã đóng, cậu nghĩ, thì đây là chỗ duy nhất chẳng ai phải cẩn thận. Cậu dựng cái cào vào bánh xe. Bánh xe nhích một phần tư nấc, còn cậu cứ thế cào tiếp. Một phần tư nấc cho $10\sqrt{0{,}25}=5$ xen-ti-mét nước, vừa đủ đầy hai chiếc giày.

![Hình 4. Cùng một dải rộng 1 xen-ti-mét về mỗi phía, ở bốn chỗ. Càng gần lúc cống đóng, khoảng càng hẹp.](figs/04-vi.svg)

Tại $0$, quy tắc của Alice phải chia cho không nên nó im lặng. Nhưng nước vẫn thấp hơn $\varepsilon$ nếu $10\sqrt x<\varepsilon$, nghĩa là nếu $x<\left(\frac\varepsilon{10}\right)^2$. Với một xen-ti-mét thì đó là một phần trăm nấc. Vậy tại $0$ cái ao cũng liên tục, chỉ có điều ở đó phải cẩn thận hơn nhiều. Khoảng tùy theo sai số, và nó còn có thể tùy theo chỗ đang xét.

Ở số $0$ ta còn thấy một điều nữa: chỉ những vị trí có thật mới được tính. Bánh xe không xuống dưới $0$ được, nên khoảng chỉ trải về một phía. Những chỗ mà hàm số có giá trị gọi là **tập xác định** của nó, và mọi chuyện về tính liên tục chỉ nói trong tập ấy. Bác thợ xay có một bánh xe cũ kêu lách cách, chỉ dừng được ở những nấc nguyên. Cái ao của bác có liên tục tại $16$ không? Alice đáp bằng khoảng nửa nấc. Trong đó có đúng một vị trí, chính là $16$, và ở đó mực nước đúng không sai một sợi tóc. Ván nào cô cũng thắng. Một chỗ không có láng giềng nào ở gần thì chẳng có ai để nói khác nó.

![Hình 5. Bánh xe kêu lách cách. Trong khoảng nửa nấc quanh 16 không có điểm nào khác.](figs/05-vi.svg)

## Được nhiều cùng một lúc

Chẳng lẽ hàm số nào trên đời cũng phải đem ra đánh cược? Các quy tắc về giới hạn làm đỡ gần hết việc. Nếu $f$ và $g$ liên tục tại $a$ thì giới hạn của chúng ở đó bằng giá trị của chúng. Giới hạn của tổng bằng tổng các giới hạn, nên nó cũng bằng giá trị của tổng. Tích cũng vậy, thương cũng vậy nếu giá trị ở dưới khác $0$. Hàm số $x$ thì liên tục, vì khoảng có thể lấy bằng đúng sai số. Một số cố định thì không nhúc nhích bao giờ. Từ hai thứ ấy ta dựng được mọi đa thức, vì thế **đa thức nào cũng liên tục ở mọi chỗ**. Độ lớn $|x|$ cũng liên tục, vì độ lớn của hai số không bao giờ cách nhau xa hơn chính hai số ấy.

Còn thiếu một cách ghép, và cách ấy nằm ngay sau đám lau sậy. Nước ao làm quay một cối xay nhỏ. Khi nước cao $y$ xen-ti-mét, cối quay $\dfrac{y^2}{80}$ vòng mỗi phút, nên ở mức $40$ xen-ti-mét nó quay $20$ vòng. Bánh xe làm nước ao thay đổi, nước ao làm cối xay thay đổi. Bác thợ xay muốn giữ $20$ vòng ấy, lệch dưới $1$ vòng thôi. Bàn tay ở bánh xe phải cẩn thận tới đâu?

Alice bắt đầu từ cuối dây chuyền.

- Cối xay giữ được từ $19$ đến $21$ vòng nếu nước ao cách mức $40$ không quá $0{,}9$ xen-ti-mét.
- Nước ao cách mức $40$ không quá $0{,}9$ xen-ti-mét nếu bàn tay cách nấc $16$ không quá $0{,}7$ nấc.

Khoảng của cỗ máy thứ hai là $0{,}9$. Cô đưa con số ấy cho cỗ máy thứ nhất làm sai số, và cỗ máy thứ nhất đáp bằng khoảng của nó. Một dây chuyền chỉ cần có vậy: **nếu $g$ liên tục tại $a$ và $f$ liên tục tại $g(a)$ thì hàm số ghép $f(g(x))$ liên tục tại $a$**.

![Hình 6. Dây chuyền, đọc từ phải sang trái. Sai số của cối xay cho ra một khoảng của nước ao, và khoảng này lại là sai số giao cho bánh xe.](figs/06-vi.svg)

Cỗ máy thứ hai có liên tục hay không là chuyện quan trọng. Giả sử có một ngọn đèn cứ sáng mỗi khi nước không ở đúng mức $40$, và tắt khi nước ở mức $40$. Ta viết $1$ cho đèn sáng, $0$ cho đèn tắt. Ở mọi mức gần $40$ đèn cho $1$, nên giới hạn của nó tại đó là $1$. Bây giờ cho nước ao đứng ở $40$, không nhúc nhích gì cả. Giới hạn của nước ao là $40$, thế mà ngọn đèn lúc nào cũng cho $0$. Ngọn đèn không liên tục tại $40$, vì vậy không được đem giới hạn đi xuyên qua nó.

## Một xen-ti-mét dùng được vào việc gì

Chị vịt chẳng quan tâm đến cối xay. Chị chỉ muốn biết một điều: nước có ở dưới mức $41$ không? Ở nấc $16$, nước ở mức $40$, tức là còn dư $1$ xen-ti-mét. Lấy chỗ dư ấy làm sai số, ván cược cho ta cả một khoảng mà trong đó nước luôn thấp hơn cái tổ.

Dư bao nhiêu cũng làm được như thế. Nếu nước ở mức $40{,}9$, hay $40{,}999$, thì vẫn còn dư một chút, và vẫn có một khoảng, chỉ là nhỏ hơn. **Nếu một hàm số liên tục nằm dưới một vạch tại một chỗ thì nó nằm dưới vạch ấy trong cả một khoảng quanh chỗ đó.** Nằm trên vạch thì cũng thế. Vậy nếu giá trị tại một chỗ lớn hơn $0$ thì ở mọi chỗ đủ gần, giá trị cũng lớn hơn $0$.

![Hình 7. Chỗ dư của chị vịt. Vì ở một vị trí của bánh xe nước thấp hơn 41, nên trong cả một khoảng nước đều thấp hơn 41.](figs/07-vi.svg)

Hễ có người đo đạc là có tính liên tục đứng đằng sau. Không cây thước nào cho một số đúng tuyệt đối, không máy tính nào chứa hết $\sqrt2$. Khi ta thay nó bằng $1{,}41$ trong một công thức mà vẫn được một đáp số dùng được, ta đã tin rằng công thức ấy liên tục ở đó. Lấy thêm chữ số thì đáp số tốt lên bao nhiêu tùy ý. Nếu không có tính liên tục, một chữ số cuối cùng cũng đủ làm thay đổi hết thảy, và đo đạc chẳng còn nghĩa lý gì.

## Con đường đã đi

![Hình 8. Làm sao thấy được một hàm số liên tục tại một chỗ.](figs/08-vi.svg)

Bác thợ xay vừa làm vừa hát. Bài hát của bác đi giật lùi, y như cách tính của Alice.

::: {.verse}
**Bài ca của bác thợ xay**

| Cối quay tròn không vấp
| Khi mặt ao không lay.
| Mặt ao không cao thấp
| Khi bánh xe vững tay.
|
| Hỏi cối chịu được gì,
| Hỏi ao cần chi nữa,
| Rồi lên bờ mà đi
| Giữ bánh xe đầu cửa.
:::

Đến tháng Sáu, ao có bảy chú vịt con, chú nào cũng khô ráo những khi chú muốn. Oliver mua giày mới. Ông Gelsoth treo tờ giấy không thiếu gì lên tường, cạnh ba tờ còn thiếu, rồi đứng nhìn cả hàng thật lâu. Đã có ba điều phải đúng thì có bao nhiêu cách để sai?

## Bí mật toán học

> **Liên tục tại một điểm.** Cho hàm số $f$ có tập xác định $D$, và $a$ thuộc $D$. Hàm số $f$ liên tục tại $a$ nếu với mọi $\varepsilon>0$ tồn tại $\delta>0$ sao cho
>
> $$|f(x)-f(a)|<\varepsilon\quad\text{với mọi }x\text{ thuộc }D\text{ mà }|x-a|<\delta$$
>
> Nếu trong mọi khoảng quanh $a$ đều có điểm khác của $D$ thì điều này tương đương với $\lim\limits_{x\to a}f(x)=f(a)$. Nếu $a$ đứng một mình trong một khoảng nào đó thì $f$ luôn liên tục tại $a$. Hàm số **liên tục** là hàm số liên tục tại mọi điểm của tập xác định.
>
> **Theo dãy số:** $f$ liên tục tại $a$ khi và chỉ khi $f(x_n)\to f(a)$ với mọi dãy $x_n\to a$ trong $D$.
>
> **Ghép lại:** tổng, tích, tích với một số và hàm hợp của các hàm số liên tục là hàm số liên tục. Thương cũng vậy tại những điểm mà mẫu khác $0$. Đa thức, $|x|$ và $\sqrt x$ liên tục trên tập xác định của chúng.
>
> **Chỗ dư:** nếu $f$ liên tục tại $a$ và $f(a)>0$ thì có một khoảng quanh $a$ mà trong đó $f(x)>\frac{f(a)}2>0$.

Cách đọc các ký hiệu: $f(x)$ là giá trị của $f$ tại $x$, còn $f(g(x))$ nghĩa là $g$ làm trước rồi $f$ làm tiếp trên kết quả ấy, nên gọi là hàm hợp. Ở dòng cuối, chỗ dư $f(a)$ được chia đôi, và một nửa được lấy làm sai số. Ở đây người đi bộ được phép đứng lên $a$, vì giá trị tại $a$ không còn bị che nữa. Nếu $x_n\to a$ thì có thể đưa giới hạn vào trong: $\sqrt{16+\frac1n}$ tiến về $\sqrt{16}=4$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Liên tục tại một chỗ | Bàn tay trên bánh xe, mặt nước hầu như không động | Tin được một giá trị chỉ gần đúng |
| Ba điều kiện | Bốn tờ giấy treo thành hàng | Tìm xem còn thiếu cái gì |
| Khoảng và chỗ | Cái cào bên cửa cống đóng | Nhớ rằng khoảng có thể thay đổi theo chỗ |
| Chỗ đứng một mình | Bánh xe kêu lách cách | Hỏi tập xác định trước đã |
| Dây chuyền | Cối xay, ao, bánh xe, đọc từ cuối | Nối các thứ liên tục lại với nhau |
| Chỗ dư | Một xen-ti-mét của chị vịt | Từ một điểm tốt có cả một khoảng tốt |

## Thử nghĩ xem

1. Bánh xe ở nấc $4$, và nước được phép sai $1$ xen-ti-mét. Quy tắc của Alice bảo khoảng nào, và khoảng lớn nhất là bao nhiêu?
2. Trên tờ giấy thứ Hai, ta được viết một số tùy ý vào giữa trưa. Với số nào thì đường cong liên tục ở đó?
3. Hai hàm số đều không liên tục tại $0$. Tổng của chúng có thể liên tục tại $0$ không?

::: {.answers}
**Lời giải.** 1. Quy tắc bảo $\frac{1\cdot\sqrt4}{10}=0{,}2$. Nước ở giữa $19$ và $21$ nếu bánh xe ở giữa $3{,}61$ và $4{,}41$, nên khoảng lớn nhất là $0{,}39$. 2. Chỉ với $240$, tức là giới hạn. Mọi số khác đều là vết mực. 3. Có. Hãy nghĩ đến hai nhánh sông hôm mở cống: một nhánh nhảy xuống $5$, nhánh kia nhảy lên $5$. Nếu lúc giữa trưa mỗi nhánh lấy giá trị sau bước nhảy thì tổng lúc nào cũng là $236$.
:::

## Ghi chú lịch sử

**Một chứng minh dừng giữa chừng.** Vào những năm 1890, René Baire đứng đầu phần thi viết của một kỳ thi lớn ở Paris. Đến phần vấn đáp, ông được yêu cầu chứng minh hàm số mũ, một hàm số ai cũng biết, là liên tục. Ông trình bày cách chứng minh đã học ở trường, và đến giữa chừng thì nhận ra đó chỉ là một mẹo, vì nó hầu như không dùng đến định nghĩa của hàm số ấy. Các giám khảo rất nghiêm khắc với ông, và ông thất vọng vô cùng. Sau đó ông mở lại bài vở, bắt đầu nghiên cứu tính liên tục cho mọi loại hàm số. Luận án của ông về các hàm số gián đoạn ra đời năm 1899. Câu hỏi thi hôm ấy chỉ nói về một hàm số, còn ván cược trong truyện này thì chơi được với tất cả.

*Nguồn: J. J. O'Connor và E. F. Robertson, "René-Louis Baire", MacTutor, University of St Andrews.*
