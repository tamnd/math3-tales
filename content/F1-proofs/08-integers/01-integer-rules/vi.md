---
title: Nội quy của bãi đá
form: 2
quote: "Hồi trước còn có điều thứ chín. Sau mới vỡ lẽ đó là điều thứ ba đội tóc giả."
by: "Bác thợ đá, lúc lau bảng"
---

Cổng bãi đá của bác thợ treo một tấm bảng, trên có tám dòng phấn. Bác bảo: đã bước qua cổng này thì số nào cũng phải theo nội quy. Oliver đọc đi đọc lại hai lượt rồi đâm lo. Chẳng có dòng nào nói một số nhân với $0$ thì bằng $0$. Cũng chẳng có dòng nào nói âm nhân âm ra dương, trong khi hồi trước cậu phải học thuộc lòng câu ấy. Còn chỗ thiếu thứ ba thì mãi đến lúc đơn hàng buổi sáng được đưa tới, cậu mới nhận ra.

Có một tờ đơn viết: *Gửi cho tôi một viên đá, dài hơn số 0 và ngắn hơn một đốt. Tính tròn đốt, như mọi khi.*

Oliver cầm thước đi tìm. Cậu tìm sau nhà kho, dưới gầm xe, rồi tìm cả trong cặp lồng cơm trưa của bác thợ. Một tiếng sau cậu quay lại, tóc bám đầy bụi đá, và thưa rằng cậu gần như chắc chắn không có viên nào như thế. "Cháu thì gần như chắc," bác thợ nói. "Còn tấm bảng thì chắc chắn."

Tám dòng phấn làm sao biết chắc một điều mà chính chúng không hề nhắc tới?

## Tám dòng phấn

Ở bãi này, đá được đo bằng bề ngang một đốt ngón tay của bác thợ, và lúc nào cũng tròn đốt. Có cả những số nhỏ hơn $0$, vì người ta còn nợ đá nhau. Các số $\dots,-2,-1,0,1,2,\dots$ gọi là **số nguyên**, và đây là những gì tấm bảng nói về chúng. Mỗi chữ cái thay cho một số nguyên bất kỳ.

| Điều | Nội dung | Chẳng hạn |
|---|---|---|
| 1 | Tổng và tích không phụ thuộc vào thứ tự. | $3+5=5+3$ |
| 2 | Cộng ba số hay nhân ba số thì đặt ngoặc ở đâu cũng được. | $(2+3)+4=2+(3+4)$ |
| 3 | Muốn nhân một số với một tổng, ta nhân số ấy với từng số hạng rồi cộng lại: $a(b+c)=ab+ac$. | $2\,(3+4)=2\cdot3+2\cdot4$ |
| 4 | Cộng với $0$ hay nhân với $1$ thì số giữ nguyên. $0$ và $1$ khác nhau. | $7+0=7$, $\ 7\cdot1=7$ |
| 5 | Mỗi số $a$ có một số $-a$ sao cho hai số cộng lại bằng $0$. | $3+(-3)=0$ |
| 6 | Tổng và tích của hai số dương đều dương. | $2+5$, $\ 2\cdot5$ |
| 7 | Mỗi số rơi vào đúng một trong ba loại: số dương, số $0$, số đối của một số dương. | $4$, $\ 0$, $\ -4$ |
| 8 | Nhóm số nào có ít nhất một số và không có số âm thì có số nhỏ nhất. | $9,5,8$: số $5$ |

![Hình 1. Tấm bảng ở cổng. Oliver đã cầm sẵn phấn để viết thêm những dòng còn thiếu.](figs/01-vi.svg)

Điều 8 đúng cả khi nhóm có vô số số. Các số chẵn lớn hơn $0$ kéo dài mãi, vậy mà trong đó vẫn có số nhỏ nhất, là số $2$.

Hôm nay ta nhận tám dòng này làm điều cho trước. Chương 11 sẽ dựng số nguyên từ những thứ đơn giản hơn, rồi chứng minh cả tám dòng. Còn câu hỏi hôm nay là: nếu tám dòng này đúng, thì còn những gì cũng phải đúng theo?

Điều nào suy ra được từ tấm bảng, bước nào cũng có một dòng cho phép, thì khỏi cần dòng riêng. Bảng ngắn là vì thế: **những điều còn lại chứng minh được từ nó**.

## Nhân với số 0

Alice bắt đầu từ chỗ thiếu thứ nhất, $5\cdot0$. Về $0$, tấm bảng nói rất ít: cộng $0$ vào thì chẳng có gì đổi. Cô bé bèn đi từ đó: $0+0=0$. Nhân hai vế với $5$, rồi dùng Điều 3 cho vế trái.

$$5\cdot0+5\cdot0=5\cdot0$$

Chưa biết $5\cdot0$ là bao nhiêu, chỉ biết hai cái của nó bằng một cái. Bớt ở mỗi vế một cái, tức là cộng thêm số đối, mà theo Điều 5 thì số đối lúc nào cũng có. Còn lại $5\cdot0=0$.

![Hình 2. Hai hộp nặng bằng một hộp. Lấy ở mỗi bên một hộp, thì hộp còn lại ắt phải rỗng.](figs/02-vi.svg)

Trong cả đoạn ấy, số $5$ chẳng góp công gì riêng. Thay $5$ bằng số nguyên $a$ nào thì từng bước vẫn đứng vững. Vậy $a\cdot0=0$ với mọi số nguyên $a$.

## Hai món nợ bị gạch

Hai ngày đầu ở bãi, Oliver làm vỡ ba viên đá, rồi vỡ thêm ba viên nữa. Mỗi lần như thế, sổ của bác thợ có thêm một dòng $-3$. Sang ngày thứ ba, bác gạch cả hai dòng. Bác bảo mấy viên ấy vốn đã nứt sẵn.

::: {.verse}
**Hai dòng trong sổ**

| Nợ ba viên đá hôm qua,
| Sáng nay nợ tiếp, hóa ra sáu rồi.
| Bác cười: thôi, xóa cả đôi.
| Thế là lời sáu mà ngồi chơi không.
:::

Xóa đi hai món nợ, mỗi món ba viên, thì lời sáu viên. Nghe chuyện ấy, ai cũng vui lòng tin rằng $(-2)\cdot(-3)=6$. Có điều, chuyện kể không nằm trên bảng. Biết đâu đấy chỉ là một lời giao ước, và ngày xưa người ta chọn $-6$ thì cũng xong?

Không xong. Trước hết hãy xem $(-2)\cdot3$. Theo Điều 3, $2\cdot3+(-2)\cdot3$ bằng $(2+(-2))\cdot3$, tức là $0\cdot3$, tức là $0$. Nghĩa là $(-2)\cdot3$ cộng với $6$ thì được $0$. Chỉ có $-6$ làm được việc đó: nếu $x+6=0$, ta cộng $-6$ vào hai vế và thấy $x=-6$.

Rồi làm lại lần nữa, lần này với tổng của $3$ và $-3$.

$$0=(-2)\cdot(3+(-3))=\underbrace{(-2)\cdot3}_{-6}+(-2)\cdot(-3)$$

Có một số cộng với $-6$ mà ra $0$. Số ấy là $6$. Ai muốn đáp số khác thì phải xóa một trong các Điều từ 1 đến 5, mà gánh nặng nhất ở đây là Điều 3: cả hai lượt đều dùng đến nó.

![Hình 3. Số −2 nhân với 3, 2, 1, 0, −1, −2, −3. Mỗi bước sang phải tăng thêm 2. Theo Điều 3, khi thừa số xuống dưới 0 thì bước vẫn dài như cũ.](figs/03-vi.svg)

Viết $a$ và $b$ vào chỗ của $2$ và $3$, vẫn những bước ấy cho ta $(-a)\,b=-(ab)$ và $(-a)(-b)=ab$ với mọi số nguyên. Lấy $a$ bằng $1$, đẳng thức đầu cho $(-1)\cdot b=-b$. Còn vì $-a$ và $a$ cộng lại bằng $0$, nên số đối của $-a$ lại là $a$.

## Tấm gương đặt ở số 0

Điều 6 và Điều 7 nói về số dương. Từ đó có chữ "nhỏ hơn": viết $a<b$ nghĩa là $b-a$ dương. Vậy $2<5$, vì $3$ dương. Giờ nhân cả hai số với $-1$. Chúng đổi bên như người soi gương, ai đứng sau nay lại đứng trước: $-5<-2$.

![Hình 4. Nhân với −1 giống như soi vào tấm gương đặt ở số 0. Thứ tự bị đảo ngược.](figs/04-vi.svg)

Vì sao lại thế? Hãy nhìn vào hiệu. Với $2<5$, hiệu là $5-2=3$. Nhân với $4$ thì hiệu mới là $4\cdot5-4\cdot2=4\cdot3$. Theo Điều 6, số này dương, vậy $8<20$, chiều giữ nguyên. Cũng thế, hễ $a<b$ và $c$ dương thì $cb-ca=c\,(b-a)$ dương, nên $ca<cb$.

Nếu $c$ âm thì $-c$ dương. Khi đó $(-c)(b-a)=ca-cb$ dương, mà như thế nghĩa là $cb<ca$. **Nhân với số dương thì chiều giữ nguyên, nhân với số âm thì chiều đảo lại.** Chưa biết thừa số mang dấu gì thì cũng chưa biết mình đang ở trường hợp nào.

Oliver vấp đúng chỗ này. Cậu định chứng minh rằng số nguyên nào có bình phương lớn hơn chính nó thì số ấy lớn hơn $1$.

| Dòng | Oliver viết | |
|---|---|---|
| 1 | Giả sử $x\cdot x>x$. | |
| 2 | Tức là $x\cdot x>1\cdot x$. | Điều 4 |
| 3 | Bỏ $x$ ở cả hai vế: $x>1$. | |

Bạn có thấy dòng nào hỏng không? Thử $x=-3$. Bình phương của $-3$ là $9$, mà $9>-3$, thế nhưng $-3$ đâu có lớn hơn $1$. Hỏng ở dòng 3. Trong bất đẳng thức, chỉ được bỏ thừa số chung khi thừa số ấy dương, mà chưa ai nói $x$ dương cả.

Trong đẳng thức thì dấu của thừa số không gây hại, nhưng thừa số phải khác $0$. Từ $0\cdot2=0\cdot5$, xin đừng ai kết luận rằng $2=5$. Còn khi $a$ khác $0$ thì từ $ab=ac$ suy ra được $b=c$. Bởi lúc ấy $a(b-c)=0$, mà theo Điều 6 và Điều 7, tích chỉ bằng $0$ khi có một thừa số bằng $0$.

Từ tấm gương còn suy ra thêm một điều. Bình phương của một số nguyên khác $0$ thì dương. Nếu $a$ dương, đó là Điều 6. Nếu không, $-a$ dương, và $(-a)(-a)$ cũng chính là $a\cdot a$. Thành ra số $1$ dương, vì $1$ bằng $1\cdot1$ và khác $0$.

## Viên đá không ai gửi được

Giờ thì đến tờ đơn. Giả sử có những số nguyên nằm giữa $0$ và $1$. Theo Điều 8, trong đó có số nhỏ nhất. Gọi số ấy là $s$. Ta có

$$0<s<1.$$

Nhân cả ba với $s$. Vì $s$ dương nên không chiều nào bị đảo: $0<s\cdot s<s$. Nhưng hãy nhìn $s\cdot s$. Ở đây ta nhân các con số với nhau, nên kết quả lại là một con số, và có thể có viên đá dài đúng chừng ấy. Đó là một số nguyên, lớn hơn $0$, mà lại nhỏ hơn $s$. Vậy $s\cdot s$ cũng nằm giữa $0$ và $1$, và $s$ không phải là số nhỏ nhất. Chuyện này vô lý. **Giữa $0$ và $1$ không có số nguyên nào.**

![Hình 5. Khoảng giữa 0 và 1, phóng thật to. Nếu s là độ dài ngắn nhất ở đó thì con số s nhân s lại là một độ dài ngắn hơn.](figs/05-vi.svg)

Có cần đến Điều 8 không? Hãy tưởng tượng bãi đá bên cạnh, nơi người ta dùng cả phân số. Bên ấy các Điều từ 1 đến 7 vẫn đúng. Vậy mà giữa $0$ và $1$ lại có $\frac12$, có $\frac14$, $\frac18$, $\frac1{16}$, viên sau dài bằng nửa viên trước. Trong dãy này không viên nào ngắn nhất. Cho nên chỉ với các Điều từ 1 đến 7 thì mãi mãi không ai chứng minh được khoảng giữa $0$ và $1$ bỏ trống, bởi ở bãi bên cạnh khoảng ấy đâu có trống. Chính dòng cuối cùng của tấm bảng phân biệt số nguyên với phân số.

![Hình 6. Ở bãi bên cạnh, viên nào cũng có một viên khác dài bằng nửa nó. Điều 8 hỏng, và khoảng trống bị lấp đầy.](figs/06-vi.svg)

Những khoảng khác cũng trống như thế. Giả sử có số nguyên nằm giữa $7$ và $8$, bớt đi $7$ thì nó rơi vào giữa $0$ và $1$. Vậy số nguyên nào lớn hơn $7$ thì ít nhất cũng bằng $8$, và ta còn dựa vào điều này nhiều lần.

Oliver vẫn cầm viên phấn. Bác thợ cho cậu viết thư trả lời khách ở mặt sau tờ đơn: *Trong kho không có. Kho nào cũng không thể có. Muốn biết lý do, xin lấy độ dài viên đá ấy nhân với chính nó.*

## Con đường đã đi

![Hình 7. Điều gì dựa vào điều gì. Mũi tên nghĩa là "được dùng để suy ra". Chỉ ô màu cam mới cần Điều 8.](figs/07-vi.svg)

Tấm bảng không kể hết mọi điều đúng. Nó là chỗ xuất phát để đi tới những điều ấy, và bước nào cũng kiểm tra được.

::: {.verse}
**Trong kho không có**

| Đặt mua viên đá tí hon:
| Ngắn hơn một đốt mà tròn đốt cơ!
| Nếu kho có thật, bây giờ
| Tìm viên ngắn nhất, ta chờ xem sao.
|
| Đem nhân với chính nó vào,
| Ra viên ngắn nữa, viên nào nhất đây?
| Kho đành trả lại đơn này,
| Đặt viên một đốt, gửi ngay trong ngày.
:::

Giữa $2$ và $3$ cũng không có số nguyên nào. Vì vậy cây thước năm đốt đặt dọc viên đá mười hai đốt được hai lần, chứ không được ba lần, và còn thừa hai đốt. Với viên đá mười lăm đốt thì cây thước ấy đo vừa khít. Có cách nào biết thước nào vừa với viên đá nào mà khỏi phải đặt thước mỗi lần không?

## Bí mật toán học

> **Tập số nguyên** $\mathbb Z=\{\dots,-2,-1,0,1,2,\dots\}$ cùng với phép $+$ và phép $\cdot$ tuân theo tám Điều trong bảng. Từ đó, với mọi số nguyên $a,b,c$:
>
> **Số 0 và dấu.** $a\cdot0=0$, $\ (-1)\cdot a=-a$, $\ -(-a)=a$, $\ (-a)(-b)=ab$.
>
> **Thứ tự.** $a<b$ nghĩa là $b-a$ dương. Nếu $a<b$ và $c>0$ thì $ac<bc$. Nếu $a<b$ và $c<0$ thì $ac>bc$. Nếu $a\ne0$ thì $a\cdot a>0$.
>
> **Giản ước.** Nếu $ab=0$ thì $a=0$ hoặc $b=0$. Nếu $ab=ac$ và $a\ne0$ thì $b=c$.
>
> **Khoảng trống.** Giữa $0$ và $1$ không có số nguyên nào. Vì thế $a<b$ cũng chính là $a+1\le b$.
>
> **Giá trị tuyệt đối.** $\lvert a\rvert$ bằng $a$ nếu $a\ge0$, và bằng $-a$ nếu $a<0$. Đó là khoảng cách đến số $0$, và $\lvert ab\rvert=\lvert a\rvert\,\lvert b\rvert$.

Cách đọc các ký hiệu: $\mathbb Z$ là tập gồm mọi số nguyên. Dấu trừ trong $-a$ đọc là "số đối của $a$", và số đối ấy dương khi $a$ âm: $-(-3)=3$. Viết $\lvert -3\rvert=3$, đọc là "giá trị tuyệt đối của âm ba bằng ba": giữ độ lớn, không kể nằm bên nào số $0$. Dấu chỉ đổi bên, nên $\lvert(-2)\cdot3\rvert=6=2\cdot3$. Điều 1, Điều 2 và Điều 3 là các tính chất giao hoán, kết hợp và phân phối. Điều 8 có tên là nguyên lý sắp thứ tự tốt, và Chương 7 đã cho thấy nguyên lý ấy làm được đúng những việc mà quy nạp làm được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một bản nội quy ngắn | Tấm bảng ở cổng | Biết chứng minh được phép dùng những gì |
| $a\cdot0=0$ | Hai hộp nặng bằng một hộp | Bỏ đi mọi thứ nhân với $0$ |
| $(-a)(-b)=ab$ | Hai món nợ bị gạch | Tính với nợ, và với những thứ đi lùi |
| Bất đẳng thức đảo chiều | Tấm gương ở số $0$ | Hỏi dấu trước khi nhân |
| Giữa $0$ và $1$ không có gì | Viên đá tự làm mình ngắn đi | Từ "lớn hơn $7$" suy ra "ít nhất là $8$" |

## Thử nghĩ xem

1. Một người bạn bảo: "$-a$ là số âm, vì có dấu trừ đứng trước." Bạn ấy nói đúng không?
2. Trong chứng minh về viên đá ngắn nhất, ta nhân $0<s<1$ với $s$. Nếu chỉ có $s<1$, còn $s$ có thể bằng $0$, thì hỏng ở đâu?
3. Ở bãi bên cạnh, nơi dùng cả phân số, những số $x$ nào có $x\cdot x>x$?

::: {.answers}
**Lời giải.** 1. Chưa chắc. Nếu $a=-3$ thì $-a=3$. Dấu trừ nói "số đối", mà số đối của một số âm là số dương. Với $a=0$ thì $-a$ bằng $0$. 2. Với $s=0$, nhân xong hai vế cùng bằng $0$, nên $s\cdot s<s$ là sai. Bước này cần $s$ dương, và ta có điều đó vì $s$ lớn hơn $0$. 3. Các số âm và các số lớn hơn $1$. Nếu $x$ âm thì bình phương dương, nên lớn hơn $x$. Nếu $x$ dương thì được bỏ $x$ ở hai vế, và còn lại $x>1$. Với $0$ và $1$ thì hai vế bằng nhau.
:::

## Ghi chú lịch sử

**Của cải và nợ nần.** Năm 628, nhà toán học Ấn Độ Brahmagupta viết xong một cuốn sách có quy tắc tính với số 0 và với những số nhỏ hơn 0. Ông gọi số dương là của cải, số âm là món nợ. Trong các quy tắc của ông có những câu này: nợ bớt đi 0 vẫn là nợ, lấy 0 bớt đi một món nợ thì được của cải, và tích của hai món nợ là của cải. Ông cũng viết rằng của cải hay món nợ nhân với 0 thì bằng 0. Ông còn thử chia cho 0, và cho rằng 0 chia 0 bằng 0. Ngày nay người ta để trống trường hợp ấy, không gán giá trị nào. Những quy tắc còn lại ở đây đều suy ra được từ tấm bảng.

*Nguồn: MacTutor, Đại học St Andrews, "Brahmagupta".*

**Con số lành lặn.** Số nguyên là số còn nguyên vẹn, và ngày trước có nhiều từ để nói điều ấy. Leonardo thành Pisa, thường gọi là Fibonacci, viết bằng tiếng Latinh *numerus sanus*, nghĩa là con số khỏe mạnh. Các tác giả Ý Piero della Francesca và Luca Pacioli dùng *numero sano* với cùng nghĩa, và đến năm 1567 Pietro Cataneo vẫn dùng. Heinz Lüneburg viết rằng kể từ Fibonacci, cái tên khỏe mạnh ấy đã sống ít nhất 350 năm. Các từ *integer* và *intero* cũng được dùng trong thời gian đó, và *integer* là từ tiếng Anh ngày nay. Con số khỏe mạnh là con số không sứt mẻ, giống như những viên đá tròn đốt trong bãi của bác thợ.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ I, MacTutor.*
