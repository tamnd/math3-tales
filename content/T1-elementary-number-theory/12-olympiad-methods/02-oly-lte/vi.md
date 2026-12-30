---
title: Số ba nằm sâu đến đâu
form: 2
quote: "Con số ấy to thật, nhưng tôi đã bắt tay vào việc rồi. Tôi gọt xong viên phấn."
by: "Ông Karrdom, thợ bện thừng, ở chiếu nghỉ thứ hai"
---

Ở chiếu nghỉ thứ hai có một con số chạy dọc theo tường. Nó gồm 220 chữ số, lượn quanh chiếu nghỉ bốn vòng mới hết, và chỗ hết là một cánh cửa có cắm chiếc chìa khóa to. Bên cạnh chìa, ai đó viết bằng cùng một thứ sơn: *Tôi là* $2^{729}+1$. *Trong tôi có bao nhiêu số ba thì xoay chìa bấy nhiêu lần. Xoay thừa hay xoay thiếu, tôi đều bắt làm lại từ đầu.*

Trước bức tường, ông Karrdom thợ bện thừng ngồi trên một cuộn dây. Ông to ngang, chậm rãi, đeo chiếc thắt lưng có mười một cái nút. Ông làm việc này từ mùa xuân. Ông lấy phấn chia con số cho ba, hết dải giấy này sang dải giấy khác, và cứ một lần chia hết thì thắt một nút vào sợi dây nhỏ. Sợi dây đã có ba nút. Hồi tháng Tám, con mèo nằm ngủ đè lên một chữ số, thế là ông phải làm lại từ đầu.

Oliver nhanh hơn nhiều. Cậu đi một lượt quanh chiếu nghỉ, đếm hết những chữ số 3 nhìn thấy trên tường, rồi xoay chìa 25 lần. Có tiếng gì như tiếng ho sau cánh cửa, và chiếc chìa bật về chỗ cũ.

Vậy số ba nằm *trong* một con số là gì, nếu không phải chữ số 3 trên tường? Và muốn tìm ra, có nhất thiết phải ngồi chia một con số khổng lồ không?

![Hình 1. Toàn bộ con số ở chiếu nghỉ thứ hai. Các chữ số 3 được in đậm, nhưng đó không phải những số ba mà cánh cửa muốn hỏi.](figs/01-vi.svg)

## Những nút thắt trên dây

Ông Karrdom lấy một sợi thừng dài 513 mét ra giảng. Sợi thừng cắt được thành ba đoạn bằng nhau, mỗi đoạn 171 mét. Một đoạn như thế lại cắt ba được nữa, còn 57 mét, rồi cắt ba lần nữa, còn 19 mét. Đến đây là hết. Muốn giữ số mét tròn thì 19 không cắt làm ba được.

![Hình 2. Sợi thừng 513 mét cắt ba được đúng ba lần. Đoạn cuối cùng dài 19 mét.](figs/02-vi.svg)

Vậy trong 513 có ba số ba, vì $513=3\cdot3\cdot3\cdot19$. Đó là một độ sâu: ta đi từ 513 xuống từng bậc, và đếm xem được mấy bậc thì số ba hết chỗ đặt chân. Ta viết $v_3(513)=3$, đọc là "độ sâu của 3 trong 513". Độ sâu của 3 trong 20 là 0, trong 6 là 1. Các chữ số không có tiếng nói nào ở đây. Trong cách viết 513 có một chữ số 3 rành rành, vậy mà nó chẳng cho ta biết điều gì.

Con số khổng lồ $2^{729}+1$ có nhiều cô em bé nhỏ, nên Alice hỏi các cô em trước. Nếu số mũ $n$ chẵn thì $2^n+1$ không bao giờ có số ba nào. Trên mặt số 3, ta đã thấy gấp đôi một số chẵn lần thì về 1, thêm 1 nữa thành 2, mà 2 không phải bội của 3. Với số mũ lẻ thì khác.

| Số mũ $n$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $2^n+1$ | 3 | 9 | 33 | 129 | 513 | 2049 | 8193 | 32 769 |
| Số thừa số 3 trong số ấy | 1 | 2 | 1 | 1 | 3 | 1 | 1 | 2 |
| Số thừa số 3 trong $n$ | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 1 |

Số lớn hơn không có nghĩa là nhiều thừa số 3 hơn. Trong 8193 chỉ có một, còn trong 513 có tới ba. Nhưng hãy nhìn hai hàng cuối. Hàng trên lúc nào cũng hơn hàng dưới đúng một, như thể mỗi con số đếm các thừa số 3 trong số mũ của mình rồi góp thêm một thừa số riêng.

![Hình 3. Các thừa số 3 trong những số dạng 2ⁿ + 1, với n lẻ đến 27. Khối dưới cùng lúc nào cũng có. Những khối bên trên là các thừa số 3 của số mũ.](figs/03-vi.svg)

Quy luật ấy đúng đến 27, khi $2^{27}+1=134\,217\,729$ có bốn thừa số 3. Nếu đến 729 vẫn đúng thì xong việc, vì $729=3^6$. Nhưng một loạt trường hợp đúng thì vẫn chỉ là một loạt trường hợp. Trong lúc chờ, Alice viết mấy câu này tặng sợi dây của ông Karrdom:

::: {.verse}
**Phép chia dài**

| Mùa xuân ông ngồi xuống,
| Cầm phấn chia cho ba.
| Tháng sáu thắt một nút,
| Uống chín mươi chén trà.
|
| Tháng tám mèo ngủ gật,
| Đè lên số tám tròn.
| Phép chia đi vòng tránh,
| Càng tránh càng sai hơn.
|
| "Vội gì!" ông thủng thẳng,
| "Tính cũng như kéo dây:
| Đầu này ta cứ kéo,
| Đầu kia rồi về tay."
:::

## Vì sao mỗi bước thêm đúng một số ba

Từ số mũ 3 lên số mũ 9 thì làm thế nào? Lấy $2^3=8$ rồi nâng lên lũy thừa ba, vì $8\cdot8\cdot8=2^9$. Vậy cần biết $x+1$ thay đổi ra sao khi $x$ biến thành $x^3$. Có một cách tách quen thuộc, bạn nhân ra là kiểm tra được:

$$x^3+1=(x+1)(x^2-x+1)$$

Với $x=8$, dòng này nói $513=9\cdot57$. Dấu ngoặc thứ nhất là con số cũ, $2^3+1$, có hai thừa số 3. Dấu ngoặc thứ hai là phần mới, và $57=3\cdot19$ góp vào một thừa số 3. Tất cả là ba.

Vì sao đúng một, không phải hai, cũng không phải chẳng có gì? Số $x+1$ của ta là bội của 3. Vậy $x$ kém một bội của 3 đúng một đơn vị, và ta viết được $x=3s-1$. Với 8 thì đó là $3\cdot3-1$. Thay vào dấu ngoặc thứ hai:

$$\begin{gathered}
x^2-x+1=(9s^2-6s+1)-(3s-1)+1\\
=9s^2-9s+3=3\,(3s^2-3s+1)
\end{gathered}$$

Thừa số 3 mới đứng ngay phía trước. Phần còn lại hơn một bội của 3 đúng một đơn vị, bất kể $s$ là số nào. Trong đó không thể giấu thêm số ba thứ hai. Vậy mỗi lần số mũ gấp ba, độ sâu tăng một, và chỉ một mà thôi.

Bây giờ con số khổng lồ là một cầu thang. Các số mũ 1, 3, 9, 27, 81, 243 và 729 là những bậc thang. Ở bậc thấp nhất là $2+1=3$, có một thừa số 3. Ta bước lên sáu lần, mỗi lần thêm một thừa số.

![Hình 4. Cầu thang lên đến số mũ 729. Mỗi bậc, số mũ gấp ba và số thừa số 3 tăng thêm một.](figs/04-vi.svg)

Phải xoay chìa bảy lần. Ông Karrdom nhìn ba cái nút của mình, im lặng một lúc. Rồi ông thắt liền một mạch bốn nút nữa, nét mặt như người vừa cởi được đôi giày chật.

## Số mũ không có thừa số ba

Thế còn 5, 7 hay 13? Những số mũ ấy không có thừa số 3, và bảng cho thấy không có gì thêm vào thừa số ban đầu. Lấy số mũ 5 thì thấy rõ lý do. Vẫn cách tách ấy cho một dấu ngoặc dài hơn:

$$x^5+1=(x+1)(x^4-x^3+x^2-x+1)$$

Trên mặt số 3, số $x$ của ta đứng ở $-1$, ngay trước chỗ $0$. Vậy $x^2$ đứng ở $1$, $x^3$ lại ở $-1$, còn $x^4$ ở $1$. Tính cả các dấu trong ngoặc, mỗi phần trong năm phần đều được kể là $1$. Cộng lại thành 5, mà 5 không phải bội của 3.

![Hình 5. Mỗi phần trong dấu ngoặc thứ hai để lại một viên sỏi. Ba phần thì sỏi đủ một đống ba viên. Năm phần thì lẻ ra hai viên.](figs/05-vi.svg)

Với số mũ lẻ nào cũng vậy: số mũ là bao nhiêu thì dấu ngoặc có bấy nhiêu phần, và mỗi phần để lại một viên sỏi. Nếu số mũ không phải bội của 3 thì sỏi không xếp vừa thành những đống ba viên, và dấu ngoặc không có thừa số 3 nào. Mỗi số lẻ $n$ gồm các thừa số 3 của nó và một phần còn lại không chia hết cho 3. Hãy đi bước với phần còn lại trước, bước này không thêm gì, rồi cứ mỗi thừa số 3 thì đi thêm một bước. Toàn bộ quy luật của $2^n+1$ với $n$ lẻ là như thế: số thừa số 3 của $n$, cộng thêm một.

## Quy luật cho các số nguyên tố khác, và rắc rối của số hai

Không chỉ số 3 mới nằm như vậy. Lấy hai số $a$, $b$ và một số nguyên tố lẻ $p$ là ước của hiệu của chúng. Khi đó độ sâu của $p$ trong $a^n-b^n$ bằng độ sâu trong $a-b$ cộng với độ sâu trong $n$. Người ta gọi đây là **nâng số mũ**. Phép chứng minh cũng gồm hai loại bước như trên: một dấu ngoặc có $n$ phần, không thêm gì nếu $p$ không là ước của $n$, và một bước với số mũ $p$, thêm đúng một. Trường hợp của ta là $a=2$ và $b=-1$. Hiệu của chúng là 3, còn $(-1)^n$ bằng $-1$ vì $n$ lẻ.

Quy luật có ba điều kiện, và bỏ điều kiện nào cũng hỏng.

| Điều kiện | Một trường hợp thiếu nó | Quy luật sẽ nói | Sự thật |
|---|---|---|---|
| $p$ là ước của $a-b$ | các số 7 trong $2^{42}-1$ | chưa bắt đầu được, vì $2-1=1$ | hai số 7 |
| $p$ không là ước của $a$, cũng không là ước của $b$ | $6^3-3^3=189=27\cdot7$ | $1+1=2$ số 3 | ba |
| $p$ lẻ | các số 2 trong $3^2-1=8$ | $1+1=2$ số 2 | ba |

Điều kiện đầu thường chữa được. Trên mặt số 7, gấp đôi ba lần thì về 1, nên ta khởi hành từ $2^3=8$ thay vì từ 2. Khi ấy $2^{42}-1=8^{14}-1$. Hiệu $8-1$ có một thừa số 7, số mũ $14$ có một, tất cả là hai.

Điều kiện cuối thì khó hơn. Vì sao số 2 lại khác? Với bình phương, ta tách $x^2-1=(x-1)(x+1)$. Khi $x=3$, dấu ngoặc mới là $x+1=4$, một lúc mang đến hai thừa số 2. Sau cú nhảy ấy thì yên. Từ đó về sau $x$ là bình phương của một số lẻ, mà bình phương của số lẻ thì hơn một bội của 4 đúng một đơn vị. Vậy $x+1$ hơn một bội của 4 hai đơn vị, nên chỉ có một thừa số 2. Vì thế số thừa số 2 trong $3^1-1$, $3^2-1$, $3^4-1$ và $3^8-1$ lần lượt là 1, 3, 4 và 5.

![Hình 6. Số thừa số 3 trong 2ⁿ + 1 mỗi bậc tăng một. Số thừa số 2 trong 3ⁿ − 1 thì mở đầu bằng một bậc cao gấp đôi.](figs/06-vi.svg)

## Câu đố từ Bắc Kinh

Chìa xoay đủ bảy lần và cửa mở. Mặt trong cánh cửa có một dòng chữ, nét bút của người khác: *Những số tự nhiên* $n>1$ *nào có bình phương* $n^2$ *là ước của* $2^n+1$? Đó là một bài trong kỳ thi Olympic ở Bắc Kinh năm 1990. Với $n=3$ thì được, vì 9 chia hết cho 9. Còn số nào khác không?

Tối hôm trước ta đã thấy số nguyên tố đầu tiên của một số $n$ như thế là 3. Bây giờ hãy đếm các thừa số 3. Nếu $n$ có $k$ thừa số 3 thì $n^2$ có $2k$. Còn $2^n+1$ chỉ có $k+1$.

![Hình 7. Cứ mỗi thừa số 3 của n thì bình phương đòi hai, còn 2ⁿ + 1 chỉ có một, cộng thêm một thừa số nữa cho cả chồng. Qua k = 1 là không đủ.](figs/07-vi.svg)

Vậy $2k$ không vượt quá $k+1$, tức là $k=1$. Chỉ có một thừa số 3, và $n=3m$ với $m$ không chia hết cho 3. Giả sử $m$ lớn hơn 1, gọi $q$ là ước nguyên tố nhỏ nhất của $m$. Sau $n$ lần gấp đôi, trên mặt số $q$ ta đứng ở $-1$, nên sau $2n=6m$ lần thì về 1, và cấp của 2 là ước của $6m$. Cấp ấy nhỏ hơn $q$. Vì thế nó không thể có ước nguyên tố nào lấy từ $m$, tức là nó là ước của 6. Khi đó $q$ là ước của $2^6-1=63=9\cdot7$, nên $q$ là 7. Nhưng trên mặt số 7, vòng đi chỉ ghé 1, 2 và 4, không bao giờ ghé $6$, tức là $-1$ ở đó. Vậy không có $q$ nào cả. Đáp số duy nhất là 3.

Riêng số nguyên tố đầu tiên thì không làm nổi việc này, riêng độ sâu cũng không. Phải có cả hai.

## Con đường đã đi

![Hình 8. Từ con số trên tường đến độ sâu của nó.](figs/08-vi.svg)

Cầu thang sau cánh cửa có một bậc cao gấp đôi các bậc khác, và Oliver tìm ra bậc ấy bằng đầu gối.

::: {.verse}
**Thêm một**

| Con số dài quanh vách,
| Giấy nào chép cho vừa.
| Ta nhìn xuống bậc cuối:
| Số ba ngồi từ xưa.
|
| Số mũ còn sáu nữa,
| Cộng vào là bảy ngay.
| Chẳng sờ vào chữ số,
| Chìa vẫn đủ vòng xoay.
|
| Gặp số hai, cẩn thận:
| Bậc đầu cao gấp đôi.
| Ai đi không nhìn xuống,
| Thì đầu gối biết thôi.
:::

Ba người ngồi lên bậc thang cao cho Oliver xoa đầu gối, và lắng nghe. Phía trên có ai đang vỗ tay bắt nhịp, rồi nhiều bàn chân cùng giậm xuống một lúc. Đó là lớp học nhảy. Alice nghĩ đến cầu thang trong con số khổng lồ, nơi từ bậc này ta bước được sang bậc kế tiếp. Cầu thang ấy dành cho một con số. Nếu câu đố hỏi hai số cùng lúc thì liệu cả một cặp có đi xuống cầu thang được không, và dưới chân thang có gì đang chờ?

## Bí mật toán học

> **Độ sâu.** Cho số nguyên tố $p$ và số nguyên $N\ne0$. $v_p(N)$ là số $k$ lớn nhất sao cho $p^k\mid N$, tức là số mũ của $p$ khi phân tích $N$ ra thừa số nguyên tố.
>
> **Bổ đề nâng số mũ.** Cho $p$ là số nguyên tố lẻ với $p\mid a-b$ và $p\nmid ab$, và $n\ge1$. Khi đó
>
> $$v_p(a^n-b^n)=v_p(a-b)+v_p(n)$$
>
> **Với dấu cộng.** Cho $n$ lẻ, $p$ là số nguyên tố lẻ, $p\mid a+b$ và $p\nmid ab$. Khi đó $v_p(a^n+b^n)=v_p(a+b)+v_p(n)$.
>
> **Với số 2.** Nếu $a$ và $b$ lẻ còn $n$ chẵn thì
>
> $$v_2(a^n-b^n)=v_2(a-b)+v_2(a+b)+v_2(n)-1$$

Cách đọc ký hiệu: $p\mid ab$ nói rằng $p$ là ước của $a$ hoặc của $b$, còn dấu gạch chéo trong $p\nmid ab$ nói rằng $p$ không là ước của số nào trong hai số ấy. Chữ $v$ lấy từ tên chính thức của độ sâu trong tiếng Anh, valuation, tiếng Việt là định giá $p$-adic. Các quy luật này đúng cả với số âm, miễn là hiệu khác $0$, nên lấy $b=-1$ thì được trường hợp trên bức tường.

Trong truyện, bước với số mũ $p$ mới được làm cho $p=3$. Với số nguyên tố lẻ khác, viết $a=b+pt$ rồi thay vào dấu ngoặc có $p$ phần. Kết quả là $p\,b^{p-1}$ cộng với một bội của $p^2$, nên có đúng một thừa số $p$. Trong bội ấy có tổng $0+1+\dots+(p-1)=p\,\frac{p-1}{2}$, và ở đây cần $p$ lẻ để $\frac{p-1}{2}$ là số nguyên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ sâu $v_p$ | Sợi thừng được cắt ba nhiều lần nhất có thể | So hai số khổng lồ theo từng số nguyên tố |
| Một khối và các thừa số 3 của $n$ | Những cột khối trên hàng số mũ | Biết độ sâu mà không cần biết con số |
| Dấu ngoặc mới | Ba viên sỏi đủ một đống | Thấy vì sao mỗi bước thêm đúng một |
| Số mũ không chia hết cho $p$ | Năm viên sỏi, lẻ ra hai | Biết khi nào không thêm gì |
| Số nguyên tố 2 | Bậc thang cao gấp đôi | Không dùng quy luật ở nơi nó sai |
| Hai số đếm đọ với nhau | Hai chồng khối $2k$ và $k+1$ | Chứng tỏ một bình phương là quá lớn |

## Thử nghĩ xem

1. Số $111\dots1$ phải có ít nhất bao nhiêu chữ số 1 thì mới chia hết cho 27? Hãy nhớ rằng $9\cdot111\dots1=10^n-1$.
2. Trong $6^{100}-1$ có bao nhiêu thừa số 5?
3. Trong $5^{12}-1$ có bao nhiêu thừa số 2? Hãy dùng quy luật cho số 2.

::: {.answers}
**Lời giải.** 1. Phải có 27 chữ số. Với $n$ chữ số 1, độ sâu của 3 trong $10^n-1$ là $2+v_3(n)$, và số 9 lấy bớt đi hai. Vậy số $111\dots1$ có đúng bằng ấy thừa số 3 như $n$. Muốn có ba thừa số 3 thì $n$ nhỏ nhất là 27. 2. Ba. $6-1=5$ có một thừa số 5, và $100=4\cdot25$ có hai. 3. Bốn. $5-1=4$ có hai thừa số 2, $5+1=6$ có một, $12$ có hai, rồi bớt đi một.
:::

## Ghi chú lịch sử

**Một quy luật không rõ tác giả.** Dân giải toán gọi quy luật trong truyện này là bổ đề LTE, viết tắt của "lifting the exponent", nghĩa là nâng số mũ. Amir Hossein Parvardi viết một tập ghi chép về bổ đề ấy, được chuyền tay nhau rộng rãi, bản thứ sáu đề tháng 4 năm 2011. Ông nói rằng trong giới Olympic ai cũng biết bổ đề, nhưng gốc gác của nó thì khó lần ra. Bộ sách lịch sử của Dickson có nhắc một nhận xét gần giống của Gianni: nếu số nguyên tố lẻ $p$ là ước của $a-1$ và $p^n$ là ước của $a^p-1$ thì $p^{n-1}$ là ước của $a-1$. Đó chính là một bậc trong cầu thang của ta, nhìn từ trên xuống.

*Nguồn: A. H. Parvardi, "Lifting The Exponent Lemma (LTE)", bản 6, ngày 7 tháng 4 năm 2011; L. E. Dickson, "History of the Theory of Numbers", tập I, 1919.*

**Dòng chữ trên cửa.** Kỳ thi Olympic Toán học Quốc tế lần thứ 31 diễn ra ở Bắc Kinh năm 1990, có 308 thí sinh từ 54 nước. Bài số 3 yêu cầu tìm mọi số nguyên $n>1$ sao cho $(2^n+1)/n^2$ là số nguyên. Đề bài không gợi ý một phương pháp nào. Thí sinh phải tự thấy rằng nên hỏi số nguyên tố đầu tiên của $n$, rồi sau đó phải đếm các thừa số 3. Đáp số chỉ là một con số nhỏ, còn phần lớn công sức dành cho việc chứng tỏ không còn số nào khác.

*Nguồn: Trang chính thức của Olympic Toán học Quốc tế, trang về năm 1990 và đề thi năm 1990, bài 3.*
