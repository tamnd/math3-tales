---
title: Tờ giấy có ba cây bút
form: 2
quote: "Hai đứa mình làm hết việc, còn trang đẹp nhất thì nó được viết."
by: "Cây bút thứ nhất, nói với cây bút thứ hai về cây bút thứ ba"
---

Cây bút thứ ba chưa bao giờ chạm vào sông. Nó đứng ở gian trong của trạm đo nước, giữa hai cây bút khác, không có phao, cũng không có giếng riêng. Mấy sợi dây vắt qua ròng rọc nối nó với hai bên. Hai bên nhúc nhích thì nó nhúc nhích theo.

Phía trên trạm một quãng, Sông Dài tách làm đôi để ôm lấy một hòn đảo. Cây bút thứ nhất ghi mực nước nhánh trái, cây bút thứ hai ghi mực nước nhánh phải. Người dựng cỗ máy này muốn biết cả con sông có bao nhiêu nước. Ông ta không nghĩ ra cách nào hay hơn là cộng hai mực nước lại, thế là cây bút thứ ba ghi tổng của chúng.

![Hình 1. Gian trong của trạm. Cây bút thứ ba không có phao. Nó ghi tổng của hai cây kia.](figs/01-vi.svg)

Cả ba tờ giấy đều vướng sợi dây đồng, và đến trưa ông Gelsoth đã ba lần viết chữ *lỗ*. Bây giờ ông điền xong hai dòng: *giới hạn 140* cho nhánh trái, *giới hạn 96* cho nhánh phải. Dòng thứ ba còn trống. Ông có phải mở thêm một ván cược mới cho cây bút thứ ba không? Hay từ hai giới hạn đã có, người ta tính ra được giới hạn của nó?

## Mỗi bên nửa phân

Gọi $A(t)$ và $B(t)$ là mực nước hai nhánh sau giữa trưa $t$ giờ. Hôm ấy chúng là $140+5t$ và $96+2t$.

"Chắc chắn là $236$," Oliver nói. "Nó chỉ biết cộng thôi mà." Con số ấy đúng. Nhưng chỉ có con số thì chưa thắng được ván cược, và ông Gelsoth đã ra sai số $1$ xen-ti-mét cho cây bút thứ ba. Vậy thì hai cây kia, mỗi cây cũng phải đúng trong vòng $1$ xen-ti-mét, Oliver nghĩ thế, rồi đi tìm một khoảng thời gian để cả hai làm được.

Alice ghi ra chuyện có thể xảy ra trong khoảng thời gian ấy. Bút trái có thể đứng ở $140{,}9$, bút phải có thể đứng ở $96{,}9$. Chẳng cây nào phạm luật. Cộng lại thì thành $237{,}8$, thừa mất $1{,}8$ xen-ti-mét. Cây bút thứ ba không tự mình làm sai điều gì, nhưng nó thừa hưởng cái sai của cả hai bên.

![Hình 2. Chỗ sai của hai cây bút cộng dồn vào nhau. Nếu mỗi cây được sai tới 1 thì tổng có thể sai gần 2. Nếu mỗi cây chỉ được một nửa thì tổng sai không quá 1.](figs/02-vi.svg)

Thế thì phải đem một xen-ti-mét ấy ra chia. Alice cho mỗi bên một nửa. Nhánh trái mỗi giờ dâng $5$ xen-ti-mét, nên nó giữ được nửa phần của mình trong $0{,}1$ giờ về mỗi phía của giữa trưa, tức là $6$ phút. Nhánh phải mỗi giờ dâng $2$ xen-ti-mét, nó giữ được trong $0{,}25$ giờ, tức là $15$ phút. Alice nên nói khoảng nào? Trong khoảng ngắn hơn thì cả hai cây bút cùng đúng một lúc.

| | Giới hạn | Được sai | Đúng trong vòng |
|---|---:|---:|---:|
| Nhánh trái | 140 | 0,5 cm | 6 phút |
| Nhánh phải | 96 | 0,5 cm | 15 phút |
| Tổng | 236 | 1 cm | 6 phút |

![Hình 3. Ba tờ giấy quanh giữa trưa. Trong khoảng 6 phút, mỗi nhánh nằm trong dải hẹp của mình, nên tổng nằm trong dải rộng.](figs/03-vi.svg)

Cách làm ấy không cần đúng $1$ xen-ti-mét, cũng không cần đường thẳng. Với sai số $\varepsilon$, ta xin mỗi cây bút $\varepsilon/2$, rồi lấy khoảng nhỏ hơn trong hai khoảng. Hai hàm số có giới hạn thì tổng của chúng cũng có giới hạn, và giới hạn ấy bằng tổng hai giới hạn:

$$\lim_{t\to0}\bigl(A(t)+B(t)\bigr)=140+96=236$$

Ông Gelsoth ghi vào sổ. Còn Alice ghi một thứ khác ở mặt sau tấm thẻ.

::: {.verse}
**Cây bút thứ ba**

| Tôi không phao, chẳng ướt chân,
| Dòng sông chưa ghé một lần, vẫn ghi.
| Hai người hàng xóm viết gì
| Tôi đem cộng lại, sai thì sai chung.
|
| Muốn tôi lệch một sợi lông,
| Mỗi người nửa sợi, xin đừng lấn sang.
| Hai bên cẩn thận đàng hoàng
| Thì tôi vẽ được một trang ra trò.
:::

## Hai bên nhảy, một bên đứng yên

Oliver thích quy tắc ấy đến nỗi cậu dùng luôn theo chiều ngược lại. Cây bút thứ ba mà yên thì hai cây kia cũng phải yên, cậu suy ra như vậy. Mấy hôm sau, đường kẻ của nó đi thẳng qua giữa trưa ở mức $236$, phẳng như mặt bàn. Thế là cậu ghi *giới hạn 140* và *giới hạn 96* cho hai nhánh mà chẳng buồn nhìn.

Đáng ra cậu nên nhìn. Đúng mười hai giờ trưa hôm ấy có người mở cái cống giữa hai nhánh. Năm xen-ti-mét nước từ nhánh trái đổ sang nhánh phải. Bút trái tụt từ $140$ xuống $135$, bút phải vọt từ $96$ lên $101$.

![Hình 4. Hôm mở cống. Hai nhánh cùng nhảy lúc trưa, còn tổng của chúng không nhúc nhích.](figs/04-vi.svg)

Lúc trưa không nhánh nào có giới hạn, vậy mà tổng lại có, vì bước nhảy bên này che mất bước nhảy bên kia. Quy tắc chỉ đi một chiều. Biết hai giới hạn thì biết giới hạn của tổng. Biết giới hạn của tổng thì chưa biết gì về từng phần.

## Cửa cống và hình chữ nhật

Trên sông không phải cái gì cũng đem cộng. Nước chảy qua một cửa cống đang mở, và nước qua nhiều hay ít là tùy diện tích chỗ hở, tức là chiều rộng nhân chiều sâu. Giả sử gần giữa trưa, chiều rộng tiến về $3$ mét và chiều sâu tiến về $2$ mét. Diện tích có tiến về $6$ mét vuông không?

![Hình 5. Chỗ hở của cửa cống. Nếu cả hai cạnh hơi dài quá thì diện tích thừa ra hai dải và một góc nhỏ.](figs/05-vi.svg)

| Rộng | Sâu | Diện tích | Thừa |
|---:|---:|---:|---:|
| 3,1 | 2,1 | 6,51 | 0,51 |
| 3,01 | 2,01 | 6,0501 | 0,0501 |
| 3,001 | 2,001 | 6,005001 | 0,005001 |

Nhìn hình thì thấy lý do. Phần thừa gồm một dải dài $2$, một dải dài $3$ và một cái góc. Hai dải giữ nguyên chiều dài, chỉ có bề dày thay đổi. Bề dày tiến về $0$ thì một dải có chiều dài cố định cũng có diện tích tiến về $0$, còn cái góc thì mỏng theo cả hai phía. Vậy ta cho mỗi mảnh một phần ba sai số, và ván cược thắng: **giới hạn của tích bằng tích các giới hạn**. Khi một thừa số là số cố định, chẳng hạn $7$, ta có một trường hợp riêng. Bảy lần một hàm số tiến về bảy lần giới hạn của nó.

Với thương thì phải dè chừng hơn. Một bể $12$ mét khối được một dòng nước đổ đầy. Nếu dòng nước tiến về $3$ mét khối mỗi phút thì thời gian tiến về $\frac{12}3=4$ phút, và dòng nước có sai một chút cũng chẳng hại gì: $2{,}99$ thì mất khoảng $4{,}01$ phút. Nhưng khi dòng nước gần bằng $0$, vẫn chút sai ấy lại thành tai họa. Dòng $0{,}02$ cần $600$ phút, dòng $0{,}01$ cần $1200$ phút. Vì vậy **giới hạn của thương bằng thương các giới hạn, nếu giới hạn ở dưới khác $0$**. Với dòng nước $g$, thời gian lệch so với $4$ phút là

$$\frac{12}g-4=\frac{4\,(3-g)}g$$

và trong một khoảng đủ nhỏ, $g$ luôn lớn hơn $1{,}5$, tức là hơn nửa giới hạn của nó. Khi ấy chỗ lệch này nhỏ hơn $\frac83$ lần chỗ lệch $3-g$ của dòng nước, nên cùng tiến về $0$ với nó. Giới hạn ở dưới mà bằng $0$ thì không có cái nửa nào để đứng lên.

Có mấy quy tắc này rồi, phần lớn giới hạn chẳng cần ván cược nào nữa. Khi $t$ tiến về $2$ thì hàm số $t$ tiến về $2$, còn một số cố định thì đứng nguyên chỗ cũ. Cộng và nhân lên, $t^2+3t$ tiến về $2^2+3\cdot2=10$. Đa thức nào cũng vậy: giới hạn tại một chỗ là giá trị ngay tại chỗ đó. Ra tới vô cực các quy tắc vẫn đúng. Trong $\dfrac{3t^2+t}{t^2+5}$, cả trên lẫn dưới đều lớn lên mãi, nên trước hết ta chia cả hai cho $t^2$. Khi ấy ở trên là $3+\dfrac1t$, ở dưới là $1+\dfrac5{t^2}$, và giới hạn là $\dfrac31=3$.

## Không chia cho không là gì?

Nếu giới hạn ở trên và giới hạn ở dưới đều bằng $0$ thì quy tắc im lặng. Oliver không ưa im lặng. Cậu nghĩ $0/0$ hẳn phải bằng $1$, vì số nào chia cho chính mình cũng được $1$. Rồi cậu lại nghĩ nó phải bằng $0$, vì không có gì đem chia thì ai cũng chẳng được gì. Alice viết ra ba phân số, cả ba đều là $0/0$ tại $t=0$.

| Tại | $t/t$ | $t^2/t$ | $t/t^2$ |
|---|---:|---:|---:|
| $t=0{,}1$ | 1 | 0,1 | 10 |
| $t=0{,}01$ | 1 | 0,01 | 100 |
| Tiến về | 1 | 0 | không số nào |

Cậu đoán đúng cả hai lần, mỗi lần đúng cho một phân số khác. $0/0$ không phải là một số. Nó là một câu hỏi, và muốn trả lời thì phải nhìn vào chính phân số ấy. Trên và dưới đang chạy đua xem ai về $0$ trước. Nhiều khi ta rút gọn được một thừa số chung. Với $t\ne2$, ta có

$$\frac{t^3-8}{t-2}=t^2+2t+4$$

vì $(t-2)(t^2+2t+4)=t^3-8$. Vế phải tiến về $4+4+4=12$, nên vế trái cũng thế, dù tại $t=2$ nó là $0/0$.

## Giữa hai bờ

Các quy tắc trên cần những phần có giới hạn. Gặp một phần không có thì làm sao? Trên tờ giấy gây cãi nhau, mặt nước lên xuống giữa $230$ và $250$ càng lúc càng nhanh, và lúc trưa không có giới hạn. Một hôm khác, sóng đã mệt. Chúng vẫn dồn dập y như thế, nhưng trước giữa trưa $s$ giờ thì mặt nước không bao giờ cách $240$ quá $10s$ xen-ti-mét.

![Hình 6. Sóng mệt giữa hai bờ thẳng. Hai bờ gặp nhau ở 240, sóng cũng đành phải về đó.](figs/06-vi.svg)

Hãy kẻ hai đường $240-10s$ và $240+10s$. Chúng như hai bờ của một con lạch cứ hẹp dần, còn đường cong là chiếc thuyền ở giữa. Cả hai bờ tiến về $240$. Khi cả hai bờ đã nằm trong dải của ván cược thì mọi thứ ở giữa cũng nằm trong dải. Thế nên chiếc thuyền tiến về $240$, người lái có loạng choạng đến đâu cũng vậy. Đó là **quy tắc kẹp**: một hàm số nằm giữa hai hàm số có cùng giới hạn thì cũng có giới hạn ấy.

Một quy tắc họ hàng nói về thứ tự. Nếu một đường không bao giờ nằm trên một đường khác, và cả hai đều có giới hạn, thì giới hạn thứ nhất không vượt quá giới hạn thứ hai. Nhưng hai giới hạn vẫn có thể bằng nhau, dù hai đường không hề chạm nhau. Với $t\ne0$, số $t^2$ lúc nào cũng lớn hơn $0$, mà giới hạn của nó tại $0$ lại là $0$.

## Cỗ máy bảo là không

Còn một việc nữa, và ở đây một công thức đúng mà viết dở thì phải trả giá đắt. Một mảnh vườn vuông rộng $1$ mét vuông. Diện tích tăng thêm một chút $x$. Tính trên mỗi mét vuông tăng thêm, cạnh vườn dài ra bao nhiêu? Cạnh trở thành $\sqrt{1+x}$, vậy câu trả lời là

$$\frac{\sqrt{1+x}-1}x$$

Tại $x=0$ đây là $0/0$. Ông Gelsoth có một cỗ máy tính bằng đồng, tính với sáu chữ số thập phân. Oliver cho nó ăn những $x$ mỗi lúc một nhỏ, vì $x$ càng nhỏ thì đáp số ắt càng tốt.

| $x$ | Căn do máy tính | Đáp số của máy | Đáp số theo dạng viết khác |
|---:|---:|---:|---:|
| 0,1 | 1,048809 | 0,488 | 0,488088 |
| 0,001 | 1,000500 | 0,500 | 0,499875 |
| 0,000003 | 1,000001 | 0,333 | 0,500000 |
| 0,0000005 | 1,000000 | 0,000 | 0,500000 |

Ở dòng cuối, người ta hỏi cỗ máy một chuyện xảy ra phía sau chữ số thập phân thứ sáu của nó, và nó trả lời bằng một số không sạch bong. Oliver đã sắp tin rằng mảnh vườn thôi không lớn nữa.

Giáo sư Abel cầm lấy tờ giấy, nhân cả trên lẫn dưới với $\sqrt{1+x}+1$ rồi trả lại, chẳng nói một lời. Bây giờ ở trên là $(1+x)-1=x$, và $x$ được rút gọn:

$$\frac{\sqrt{1+x}-1}x=\frac1{\sqrt{1+x}+1}$$

Căn ấy nằm giữa $1$ và $1+x$, hai đầu cùng tiến về $1$, nên theo quy tắc kẹp nó cũng tiến về $1$. Phân số tiến về $\frac1{1+1}=\frac12$. Hai dạng viết là cùng một hàm số, nhưng chỉ có một dạng bắt cỗ máy trừ hai số gần như bằng nhau. Tốc độ của một hòn đá rơi ở đúng một thời điểm cũng là một $0/0$ kiểu ấy, quãng đường chia cho thời gian, và cũng phải viết sang dạng khác rồi mới đọc được.

## Con đường đã đi

![Hình 7. Gặp một giới hạn ghép từ nhiều phần thì làm gì.](figs/07-vi.svg)

Chiếc thuyền giữa hai bờ cũng có một bài hát. Trong bài không nêu tên người lái, theo yêu cầu của chính anh ta.

::: {.verse}
**Giữa hai bờ**

| Người lái thuyền say sóng,
| Lượn trái rồi lượn phải.
| Hai bờ không lên tiếng,
| Chỉ hẹp dần, hẹp mãi.
|
| Anh tưởng mình tự chọn,
| Thích đi đâu thì đâu.
| Cuối lạch còn một chỗ
| Nơi hai bờ gặp nhau.
:::

Ông Gelsoth điền nốt dòng thứ ba, và trên trang giấy không còn cái lỗ nào chưa được giải thích. Tối hôm đó ông tháo sợi dây đồng ra lau. Dưới sợi dây, trên tờ giấy của nhánh trái, hóa ra lúc giữa trưa cây bút vẫn viết, và nó viết $140$. Số đáng ra phải đứng ở đó và số đang đứng ở đó là một. Một chỗ chẳng có gì trục trặc như thế thì gọi là gì?

## Bí mật toán học

> Cho $f(x)\to L$ và $g(x)\to M$ khi $x\to a$, hai hàm số có cùng tập xác định. Các quy tắc sau cũng đúng cho giới hạn một bên và giới hạn tại vô cực.
>
> **Tổng:** $f(x)+g(x)\to L+M$. **Nhân với một số:** $c\,f(x)\to c\,L$ với mọi số $c$.
>
> **Tích:** $f(x)\,g(x)\to L\,M$. **Thương:** $\dfrac{f(x)}{g(x)}\to\dfrac LM$, nếu $M\ne0$.
>
> **Kẹp:** nếu $f(x)\le h(x)\le g(x)$ ở gần $a$ và $L=M$ thì $h(x)\to L$.
>
> **Thứ tự:** nếu $f(x)\le g(x)$ ở gần $a$ thì $L\le M$.
>
> **Vì sao tổng đúng:** với $\varepsilon>0$, lấy $\delta=\min(\delta_1,\delta_2)$, trong đó $\delta_1$ làm cho $|f(x)-L|<\varepsilon/2$ và $\delta_2$ làm cho $|g(x)-M|<\varepsilon/2$. Khi đó
>
> $$\begin{gathered}|f(x)+g(x)-(L+M)|\\\le|f(x)-L|+|g(x)-M|<\tfrac\varepsilon2+\tfrac\varepsilon2=\varepsilon\end{gathered}$$

Cách đọc các ký hiệu: $f(x)\to L$ khi $x\to a$ là cách viết gọn của $\lim\limits_{x\to a}f(x)=L$. Ký hiệu $\min(\delta_1,\delta_2)$ là số nhỏ hơn trong hai số. "Ở gần $a$" nghĩa là trong một khoảng nào đó quanh $a$, không kể chính $a$. Với thương, ta chọn một khoảng mà trong đó $g(x)$ cách $0$ ít nhất $|M|/2$. Cũng có thể gửi các quy tắc này theo chân người đi bộ: đó chính là các quy tắc của dãy số, áp dụng cho từng người một.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng | Hai nửa phân gộp thành một phân | Tìm giới hạn từ giới hạn của từng phần |
| Không đi ngược | Cái cống: hai bước nhảy và một đường phẳng | Dè chừng một cái tổng đứng yên |
| Tích | Hình chữ nhật có hai dải và một góc | Thấy vì sao chỗ sai vẫn nhỏ |
| Thương | Cái bể và dòng nước cạn dần | Biết khi nào phân số nguy hiểm |
| $0/0$ | Trên và dưới chạy đua về 0 | Biết rằng từ đây mới phải làm việc |
| Kẹp | Chiếc thuyền trong con lạch hẹp dần | Xử lý một phần không có giới hạn |

## Thử nghĩ xem

1. Cây bút thứ tư cộng ba cây khác, cả ba đều có giới hạn. Ông Gelsoth ra sai số $0{,}3$ xen-ti-mét cho tổng. Mỗi cây được chia bao nhiêu, và Alice nói khoảng nào?
2. Lúc trưa, hàm số thứ nhất có giới hạn, hàm số thứ hai thì không. Tổng của chúng có thể có giới hạn không?
3. Sóng mệt không bao giờ cách $240$ quá $10s$. Nếu người ta chỉ biết sóng nằm giữa $240-10s$ và $241+10s$ thì sao?

::: {.answers}
**Lời giải.** 1. Chẳng hạn mỗi cây $0{,}1$ xen-ti-mét. Alice nói khoảng ngắn nhất trong ba khoảng. Chia cách khác cũng được, miễn là cộng lại không quá $0{,}3$. 2. Không. Nếu tổng có giới hạn thì theo các quy tắc, tổng trừ đi hàm số thứ nhất cũng có giới hạn. Nhưng tổng trừ đi hàm số thứ nhất chính là hàm số thứ hai. 3. Khi đó hai bờ tiến về $240$ và $241$. Chiếc thuyền còn cả một xen-ti-mét để lượn, và quy tắc chỉ cho biết: nếu có giới hạn thì giới hạn nằm từ $240$ đến $241$.
:::

## Ghi chú lịch sử

**Cỗ máy cộng các con sóng.** Thủy triều ở một bến cảng có thể viết thành tổng của nhiều con sóng đơn giản, có sóng do Mặt Trăng, có sóng do Mặt Trời. Từ cuối thế kỷ 19 đã có những cỗ máy làm phép cộng ấy. Mỗi con sóng có một bánh xe quay riêng, một dải dây duy nhất luồn trên luồn dưới tất cả các ròng rọc, và ở đầu dây có cây bút vẽ ra thủy triều. Một cỗ máy như thế ở Liverpool cộng được bốn mươi con sóng. Trong Thế chiến thứ hai, nó giúp dự báo thủy triều cho cuộc đổ bộ Normandy, ở một địa điểm mà người trông máy không được cho biết. Theo Arthur Doodson, người làm việc ở đó, mực nước tính ra sai không quá 1,5 xen-ti-mét. Bốn mươi bánh xe chia nhau một chỗ sai bé như thế thì mỗi bánh chẳng được bao nhiêu.

*Nguồn: P. L. Woodworth, "Tide prediction machines at the Liverpool Tidal Institute", History of Geo- and Space Sciences 11 (2020).*
