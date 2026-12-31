---
title: Hai chồng ván lẻ
form: 2
quote: "Tôi chưa làm mất chiếc tất nào. Tôi chỉ làm lạc anh em của nó."
by: "Người giặt đồ ở hẻm núi"
---

Sáng hôm sau Oliver nhất định không chịu cởi áo khoác. Cậu đi ngang bàn ăn sáng, người thẳng đơ như vừa nuốt một cây thước, và khi cậu ngồi xuống thì có cái gì gõ cộp vào ghế. Alice không cười, vì chính cô cũng không đứng dậy được. Cô đang ngồi đè lên tấm ván thừa của mình.

Bác Ponver cần ván xếp thành đôi. Lối đi qua vực gồm hai hàng ván song song, một cho chân trái, một cho chân phải, chứ đặt một tấm trơ trọi thì một chân đi còn chân kia bơi. Oliver đã đếm chồng ván của mình, được ba đôi và một tấm không cặp với ai. Đếm lại, tấm ấy vẫn còn đó. Thế là cậu đem giấu. Alice thì có bốn đôi, cũng thừa một tấm, và cô cũng xấu hổ y như vậy. Ai cũng tưởng lỗi là ở mình.

Bác Ponver chìa một tay sang trái, một tay sang phải. Đợi một lúc thì hai tấm ván cũng ló ra. Bác đặt chúng cạnh nhau xuống đất, và trên đất có một đôi.

Vậy $7$ tấm với $9$ tấm là $16$ tấm, vừa đúng tám đôi, không thừa tấm nào. May mà được thế chăng? Hay hễ hai chồng cùng lẻ thì bao giờ cũng kết thúc như thế?

::: {.verse}
**Tấm ván thừa**

| Tôi thừa một tấm ván,
| Đem giấu ở sau lưng.
| Bạn tôi cũng đứng thẳng,
| Mặt đỏ, nói ngập ngừng.
|
| Một tấm thừa thì ngượng,
| Đứng mãi chẳng dám đi.
| Hai tấm thừa ghép lại,
| Thành đôi, có thiếu gì!
:::

![Hình 1. Oliver có ba đôi và một tấm thừa. Alice có bốn đôi và một tấm thừa.](figs/01-vi.svg)

## Lẻ là lẻ ở chỗ nào?

Chừng nào chữ "lẻ" còn là một cảm giác về con số thì chưa dựng được gì bằng chữ ấy. Bác Ponver bèn ra chỗ tảng đá, nơi khắc các định nghĩa, để tra cho rõ.

- Một số là **số chẵn** nếu bằng hai lần một số nguyên: $n=2k$.
- Một số là **số lẻ** nếu bằng hai lần một số nguyên rồi thêm một: $n=2k+1$.

Số nguyên có thể là $0$, cũng có thể là số âm. Chữ cái $k$ chẳng qua là số đôi. Vậy ai bảo "bảy là số lẻ" thì phải đưa ra được một $k$. Ở đây $k$ là $3$, vì $7=2\cdot3+1$. Một con số đặt được lên bàn cho mọi người xem như thế gọi là **vật chứng**.

| Số | Viết theo đôi | Vật chứng $k$ | Tên gọi |
|---:|---|---:|---|
| 16 | $2\cdot8$ | 8 | chẵn |
| 7 | $2\cdot3+1$ | 3 | lẻ |
| 0 | $2\cdot0$ | 0 | chẵn |
| $-3$ | $2\cdot(-2)+1$ | $-2$ | lẻ |

Trong bảng có hai hàng làm nhiều người ngạc nhiên. Một chồng rỗng là chẵn: ở đó không có đôi nào, nhưng cũng không có tấm nào thừa, mà định nghĩa chỉ đòi có thế. Còn $-3$, tức là chồng ván đang nợ ba tấm, thì lẻ, vì $-4+1=-3$. Một nửa thì không làm vật chứng được. Đúng là $7=2\cdot3\tfrac12$, nhưng $3\tfrac12$ không phải số nguyên, nên câu ấy chẳng nói gì về các đôi.

![Hình 2. Số 6 có ba đôi. Số 7 có ba đôi và một tấm thừa. Số 0 không có đôi nào và cũng không có tấm thừa.](figs/02-vi.svg)

## Làm từ hai đầu

Oliver thử vài phép cộng, và phép nào cũng ngoan ngoãn.

| Hai số lẻ | Tổng | Số đôi trong tổng |
|---|---:|---:|
| 7 và 9 | 16 | 8 |
| 3 và 5 | 8 | 4 |
| 1 và 1 | 2 | 1 |
| 21 và 13 | 34 | 17 |

Đến lúc này thì cậu thừa biết bác Ponver sẽ hỏi gì, nên cậu tự hỏi trước. Câu ấy nằm trên cái gì? Không nằm trên bảng này được. Bảng có bốn hàng, mà điều cần khẳng định thì nói về mọi số lẻ: *nếu $m$ và $n$ là số lẻ thì $m+n$ là số chẵn.*

Alice nhìn sang bờ bên kia và không thấy làm sao mà đến được đó. Đứng ở mép vực thì có ai nhìn ra cả đường đi đâu. Vì thế lần nào bác Ponver cũng làm hai việc nhỏ trước đã.

**Ở bờ bên này, bác viết rõ điều đã cho.** Số $m$ là số lẻ. Theo định nghĩa, có một số nguyên $k$ sao cho $m=2k+1$. Số $n$ cũng là số lẻ, nên có một số nguyên $j$ sao cho $n=2j+1$.

**Ở bờ bên kia, bác viết rõ điều cần có.** Tổng $m+n$ phải là số chẵn. Theo định nghĩa, nghĩa là tổng ấy phải bằng hai lần một số nguyên nào đó. Vậy chỉ còn phải hỏi: số nguyên *nào*?

Xong hai việc ấy thì vực đã bớt rộng. Bên này có hai đẳng thức, bên kia có một chỗ trống đang đợi một số nguyên. Ở giữa chỉ còn số học ở trường:

$$\begin{aligned}m+n&=(2k+1)+(2j+1)\\&=2k+2j+2\\&=2(k+j+1).\end{aligned}$$

Số $k+j+1$ là số nguyên, vì $k$, $j$ và $1$ đều là số nguyên. Vật chứng đây rồi, vậy $m+n$ là số chẵn. Với hai chồng ván của hai bạn thì $k=3$ và $j=4$, và $3+4+1=8$ là số đôi trên mặt đất. Nhìn kỹ còn thấy số $1$ ấy từ đâu ra: đó là đôi ghép từ hai tấm ván thừa.

![Hình 3. Ghép hai chồng. Đôi nào vẫn nguyên đôi ấy, còn hai tấm thừa làm thêm một đôi.](figs/03-vi.svg)

Cách làm này gọi là **chứng minh trực tiếp**. Ta xuất phát từ điều đã cho, đi từng bước, và đến được điều cần có. Khi viết ra thì viết từ bờ bên này. Còn khi *nghĩ* thì có thể nghĩ từ cả hai phía, và phần lớn mọi người vẫn làm thế.

![Hình 4. Trước hết viết rõ cả hai bờ. Sau đó chỉ còn thiếu đoạn giữa.](figs/04-vi.svg)

## Thiếu một chữ cái

Oliver thích quá, bèn tự viết một chứng minh, mà lại còn tìm được cách ngắn hơn. Chỉ cần một chữ cái là đủ.

> Hai số $m$ và $n$ đều là số lẻ. Vậy $m=2k+1$ và $n=2k+1$. Khi đó $m+n=4k+2=2(2k+1)$, và số này là số chẵn.

Câu cuối đúng, và đẳng thức nào kiểm tra lại cũng thấy ổn. Bác Ponver xếp bảy tấm ván lên đầu trái, bảy tấm lên đầu phải, và tấm ván của Oliver chịu được. Rồi bác xếp bảy tấm bên trái, chín tấm bên phải, và nó gãy đôi.

Bạn hãy đọc lại trước khi đi tiếp. Sai ở đâu?

Sai ở câu thứ hai. Câu ấy viết $m$ là $2k+1$, rồi lại viết $n$ cũng là $2k+1$, vẫn chữ cái $k$ ấy. Thế tức là nói $m$ và $n$ bằng nhau, mà đề bài đâu có cho thế. Với $7$ thì $k$ là $3$, với $9$ thì $k$ là $4$, và một chữ cái không thể là cả hai số. Cái mà Oliver thật sự chứng minh được là một câu nhỏ hơn: một số lẻ cộng với *chính nó* thì ra số chẵn. Câu ấy đúng, nhưng không phải câu viết trên tấm ván.

![Hình 5. Một chữ cái cho hai chồng ván. Nếu k là 3 thì đôi thứ tư của Alice không có mặt trong chứng minh.](figs/05-vi.svg)

Vật chứng cho $m$ và vật chứng cho $n$ lấy từ hai chồng ván khác nhau, chẳng ai biết chúng có bằng nhau không. Vì thế mỗi vật chứng phải có một chữ cái riêng. Nếu tình cờ chúng bằng nhau thì cũng chẳng hỏng gì.

## Khay bánh

Buổi chiều có một khay bánh quy, $5$ hàng, mỗi hàng $7$ cái. Oliver bây giờ đã thận trọng hơn. Cộng hai số lẻ thì ra số chẵn, cậu nói, vậy chắc nhân cũng thế. Alice thì lấy ngón tay ghép bánh thành đôi.

![Hình 6. Năm hàng, mỗi hàng bảy cái bánh. Cái nào cũng có bạn, trừ cái cuối cùng.](figs/06-vi.svg)

Bốn hàng đầu là hai cặp hàng, ở đó cái bánh nào cũng có bạn ngay trên hoặc ngay dưới. Ở hàng thứ năm có ba đôi nằm cạnh nhau, rồi còn một cái trơ trọi. Hóa ra $35=2\cdot17+1$. Oliver đoán sai, nhưng cũng chính hình ấy cho biết điều gì mới đúng: *lẻ nhân lẻ ra lẻ.* Giờ lại làm hai việc cũ ở hai bờ. Đã cho $m=2k+1$ và $n=2j+1$. Cần tìm một số nguyên cho thấy $mn$ là số lẻ.

Hai dấu ngoặc, mỗi dấu ngoặc có hai phần, thì cho bốn tích, vì mỗi phần bên này gặp từng phần bên kia. Trên khay bánh, $5\cdot7=(4+1)(6+1)$, và bốn tích là $4\cdot6=24$, $4\cdot1=4$, $1\cdot6=6$, $1\cdot1=1$, cộng lại bằng $35$. Viết bằng chữ cái thì bốn tích ấy là $4kj$, $2k$, $2j$ và $1$.

$$\begin{aligned}mn&=(2k+1)(2j+1)\\&=4kj+2k+2j+1\\&=2(2kj+k+j)+1.\end{aligned}$$

Vật chứng là $2kj+k+j$. Trên khay bánh thì $k=2$ và $j=3$, tính ra $12+2+3=17$ đôi và một cái bánh, cái ấy về phần con mèo. Nhờ thế ta biết $2003\cdot2005$ là số lẻ, khỏi cần nhân cũng biết. Và nếu hai số bằng nhau thì ta có một hệ quả mà ngày mai sẽ dùng đến: **bình phương của một số lẻ là số lẻ.**

Khi nào nên chọn lối trực tiếp? Khi điều đã cho là thứ có thể đem ra tính, như $2k+1$ chẳng hạn. Còn khi điều đã cho không có chỗ nào để nắm thì nên tìm lối khác.

## Con đường đã đi

![Hình 7. Điều cần chứng minh nằm trên cái gì. Định nghĩa "số lẻ" dùng ở bờ bên này, định nghĩa "số chẵn" dùng ở bờ bên kia.](figs/07-vi.svg)

Chiều xuống, tám đôi ván đã nằm vắt qua vực, và Oliver đã cởi áo khoác. Bác Ponver đóng nốt cái đinh cuối, vừa gõ búa vừa đọc:

::: {.verse}
**Hai đầu cầu**

| Đề cho gì, viết cho ra,
| Cần gì cũng viết cho ta dễ nhìn.
| Hai đầu đã rõ như in,
| Chỉ còn đoạn giữa, cứ tin mà làm.
| Số nào chữ nấy, chớ tham,
| Dùng chung một chữ thì cam chịu lầm.
:::

Rồi có một đơn hàng mới, trông rất hiền lành. Người ta cần một mặt sàn hình vuông, dài bao nhiêu tấm lát thì rộng bấy nhiêu tấm, và cả sàn chia được thành từng đôi tấm lát, không thừa tấm nào. Thợ muốn biết số tấm ở một cạnh có chẵn không. Oliver viết rõ bờ bên này: $n^2=2k$. Cậu cần $n$, tức là cần số có bình phương bằng $2k$, và thế là cậu đứng đó với căn bậc hai $\sqrt{2k}$ trong tay. Trên một thứ như vậy thì dựng được cái gì?

## Bí mật toán học

> **Định nghĩa.** Số nguyên $n$ là **số chẵn** nếu có một số nguyên $k$ sao cho $n=2k$. Số nguyên $n$ là **số lẻ** nếu có một số nguyên $k$ sao cho $n=2k+1$.
>
> **Định lý.** Cho $m$ và $n$ là hai số nguyên lẻ. Khi đó $m+n$ là số chẵn và $mn$ là số lẻ. Do đó $n^2$ cũng là số lẻ.
>
> **Chứng minh trực tiếp "nếu P thì Q".** Giả sử P. Viết rõ P nghĩa là gì. Đi tiếp bằng những bước được phép, cho đến khi gặp Q.

Cách đọc: "có một số nguyên $k$" nghĩa là có ít nhất một số như vậy, và số mà ta đưa ra là vật chứng. "Giả sử P" nghĩa là trong lúc dựng cầu ta coi P là điều đã cho. Ta không khẳng định P đúng với mọi số. Nếu một số không lẻ thì định lý không nói gì về số ấy.

Có phải số nguyên nào cũng hoặc chẵn hoặc lẻ, và không bao giờ vừa chẵn vừa lẻ? Ai cũng nghĩ vậy, nhưng các định nghĩa không hề nói thế. Rằng không số nào vừa chẵn vừa lẻ, truyện 3.4 sẽ chứng minh. Rằng không có loại thứ ba, Chương 8 sẽ chứng minh, ở chỗ người ta chia có dư.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chẵn và lẻ | Toàn đôi, hoặc toàn đôi và một tấm thừa | Có một đẳng thức để đem ra tính |
| Vật chứng | Con số đặt được lên bàn | Chỉ ra rằng "có một số như thế" |
| Chứng minh trực tiếp | Viết rõ hai bờ, rồi làm đoạn giữa | Khi điều đã cho đem ra tính được |
| Hai chữ cái khác nhau | Hai chồng ván, hai số đôi | Khỏi lỡ lời bảo hai số bằng nhau |
| Lẻ cộng lẻ, lẻ nhân lẻ | Hai tấm thừa trên đất, một cái bánh trên khay | Biết có thừa hay không mà chẳng cần đếm |

## Thử nghĩ xem

1. Dùng chữ cái để chứng minh rằng một số chẵn cộng một số lẻ thì được số lẻ. Bạn cần mấy chữ cái?
2. Có người viết: "Cho $m$ chẵn và $n$ lẻ, vậy $m=2k$ và $n=2k+1$. Khi đó $m+n=4k+1$. Tổng luôn bằng một bội của $4$ cộng thêm $1$." Hãy thử với $2$ và $3$, rồi với $2$ và $5$. Câu nào sai?
3. Bảy số lẻ cộng lại có thể bằng $100$ không?

::: {.answers}
**Lời giải.** 1. Hai chữ cái: $m=2k$ và $n=2j+1$. Khi đó $m+n=2(k+j)+1$, và $k+j$ là số nguyên. 2. Với $2$ và $3$, tổng là $5=4+1$, khớp. Với $2$ và $5$, tổng là $7$, không khớp. Câu đầu tiên sai, vì dùng cùng một chữ cái $k$ cho cả hai số, nên chỉ nói về một số chẵn và số đứng ngay sau nó. 3. Không. Lấy sáu số, chia làm ba nhóm hai số. Nhóm nào cũng có tổng chẵn, nên sáu số ấy cộng lại là số chẵn. Số thứ bảy lẻ, và theo câu 1 thì cả tổng là số lẻ. Mà $100$ là số chẵn.
:::

## Ghi chú lịch sử

**Số lẻ đem lại may mắn?** Trong vở kịch "The Merry Wives of Windsor" của Shakespeare, ngài hiệp sĩ béo Falstaff đã một lần bị quẳng xuống sông và một lần ăn đòn. Đến hồi thứ năm, ông ta nhận lời hẹn lần thứ ba và tự an ủi bằng số học: mong rằng vận may nằm ở những số lẻ. Người ta bảo, ông ta nói thêm, số lẻ có gì đó thiêng liêng, dù là trong chuyện sinh nở, chuyện may rủi hay chuyện chết chóc. Lần hẹn thứ ba cũng hỏng nốt. Trong rừng, ông ta bị lũ trẻ hóa trang thành tiên xúm vào cấu véo.

*Nguồn: William Shakespeare, "The Merry Wives of Windsor", hồi 5, Project Gutenberg, sách số 1517.*

**Ghép những đơn vị thừa.** Quyển thứ chín của bộ *Cơ sở* có một dãy định lý nhỏ về số chẵn và số lẻ. Mệnh đề 22 nói: cộng bao nhiêu số lẻ tùy ý, miễn là có một số chẵn các số ấy, thì tổng là số chẵn. Euclid làm giống hệt bác Ponver. Ông bớt ở mỗi số lẻ một đơn vị, để chỉ còn lại toàn số chẵn. Những đơn vị vừa bớt ra lại có một số chẵn cái, nên cả tổng là số chẵn. Ông không dùng chữ nào để chỉ số đôi, vì ông vẽ các số thành đoạn thẳng.

*Nguồn: David E. Joyce, "Euclid's Elements", quyển IX, mệnh đề 22, Đại học Clark.*
