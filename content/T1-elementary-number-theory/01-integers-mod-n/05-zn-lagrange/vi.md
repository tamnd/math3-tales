---
title: Hai chiếc đĩa cho bốn người khách
form: 2
quote: "Hai đĩa, tôi đã bảo mà. Trên đầu chữ x có con số hai bé tí, thế là tôi tin."
by: "Domgrun, đầu bếp, tay ngập trong chậu rửa đến tận khuỷu"
---

Một chiếc đĩa chưa ai dùng tới thì vẫn phải rửa, vì nó đã nằm trên khay và biết đâu có người đã thở vào. Bà Domgrun nghĩ như vậy. Bà là đầu bếp của ngọn tháp, thấy cái gì cũng đem chia, và không đời nào bà chịu bưng thừa một chiếc đĩa lên cầu thang.

Chủ nhật nào cũng có bánh mận, nhưng chỉ một số khách được ăn. Quy tắc đã có từ lâu. *Hãy lấy số ghế của mình nhân với chính nó. Tích rơi vào ghế 1 thì có bánh.* Viết bằng ký hiệu của chương này, bánh dành cho những ghế $x$ có $x^2\equiv1$. Ở chiếc bàn tròn bảy ghế, đó là ghế $1$ và ghế $6$, vì $6\cdot6=36=5\cdot7+1$. Bà Domgrun đã thử với bàn năm ghế, mười một ghế và mười ba ghế. Lần nào cũng có đúng hai người khách.

Chủ nhật ấy mọi người ngồi ở chiếc bàn tám ghế. Bà bưng lên hai chiếc đĩa, và bốn người khách cùng nhìn bà. Một phương trình có $x^2$ sao lại có bốn nghiệm, và ở đâu thì ta chắc chắn được là nhiều nhất chỉ có hai?

## Người khách thứ ba

Alice đi một vòng quanh bàn và tính cho từng ghế.

| Ghế $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $x^2$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 |
| rơi vào ghế | 0 | 1 | 4 | 1 | 0 | 1 | 4 | 1 |

![Hình 1. Ai được ăn bánh? Bên trái: bảy ghế, hai người khách. Bên phải: tám ghế, bốn người khách. Số ghi ở vòng ngoài là bình phương.](figs/01-vi.svg)

Ghế $1$ và ghế cuối cùng thì lúc nào cũng có bánh, vì ghế cuối là lùi lại một bước, và $(-1)\cdot(-1)=1$. Nhưng hai người ngồi ghế $3$ và ghế $5$ thì sao? Hãy xem ghế $3$. Nói $x^2$ rơi vào ghế $1$ cũng là nói $x^2-1$ rơi vào ghế $0$. Mà $x^2-1$ là một tích:

$$x^2-1=(x-1)\cdot(x+1)$$

Với $x=3$ thì đó là $2\cdot4=8$, vừa trọn một vòng. Số $2$ không trọn vòng, số $4$ cũng không, vậy mà nhân với nhau thì trọn. Hai số ấy là ước của 0, như trong truyện đầu tiên. Bàn bảy ghế không có ước của 0, vì $7$ là số nguyên tố. Ở đó, tích chỉ bằng $0$ khi có một thừa số bằng $0$. Thế thì $x-1$ bằng $0$ hoặc $x+1$ bằng $0$, và chỉ có hai ghế như vậy, không có ghế thứ ba.

## Tách ra từng nghiệm một

Chuyện chiếc bánh chỉ là mở đầu. Một biểu thức như $x^2-1$ hay $5x^3+x+2$, ghép từ các lũy thừa của $x$ và các số cố định, được gọi là **đa thức**. Số mũ lớn nhất trong đó là **bậc** của đa thức. Người ta viết đa thức là $f(x)$, đọc là "f của x", và $f(2)$ là số thu được khi thay $x$ bằng $2$. Những số làm cho đa thức bằng $0$ là các **nghiệm** của đa thức. Vậy câu hỏi về mấy chiếc đĩa của bà Domgrun là thế này: một đa thức bậc $d$ có thể có bao nhiêu nghiệm?

Lấy $x^3-1$ ở bàn bảy ghế. Đa thức này có ba nghiệm là $1$, $2$ và $4$, vì $1$, $8$ và $64$ đều dư $1$. Từ nghiệm $1$ ta tách ra được một thừa số, vì

$$x^3-1=(x-1)(x^2+x+1)$$

đúng với mọi số. Bây giờ cho $x$ là một nghiệm khác. Tích bằng $0$ mà thừa số thứ nhất thì không. Ở bàn bảy ghế, thừa số thứ hai khi ấy phải bằng $0$. Thế là mọi nghiệm còn lại đều là nghiệm của $x^2+x+1$, và bậc đã giảm đi một.

Nghiệm tiếp theo có tách ra được như thế không? Alice làm thật chậm với $f(x)=x^2+x+1$ và nghiệm $2$. Bước một, $f(2)=4+2+1=7$, tức là ghế $0$. Vậy ở bàn bảy ghế, lấy $f(x)$ trừ đi $f(2)$ thì chẳng có gì thay đổi. Bước hai, cô trừ từng phần một, và số $1$ mất đi:

$$f(x)-f(2)=(x^2-4)+(x-2)$$

Bước ba, $x^2-4=(x-2)(x+2)$. Vậy phần nào cũng chứa $x-2$, và gộp lại thì được $(x-2)(x+3)$. Ở bàn bảy ghế, $x+3$ cũng chính là $x-4$. Đó là phần còn lại, có nghiệm $4$. Sau đó chỉ còn số $1$, không có nghiệm nào nữa.

![Hình 2. Tách các nghiệm của một đa thức ở bàn bảy ghế. Mỗi nghiệm mang đi một bậc. Sau ba nghiệm chỉ còn lại số 1.](figs/02-vi.svg)

Với một đa thức $f(x)$ khác và một nghiệm $a$ bất kỳ, ba bước vẫn như thế. Ta trừ đi $f(a)$, mà $f(a)$ bằng $0$. Số cố định mất đi, còn lại những phần như $x^2-a^2$ hay $x^3-a^3$, có thể kèm một con số đứng trước. Phần nào cũng chứa $x-a$, chẳng hạn $x^3-a^3=(x-a)(x^2+ax+a^2)$. Do đó $f(x)\equiv(x-a)g(x)$, với $g$ là một đa thức có bậc kém đi một.

Mỗi nghiệm lấy mất một bậc, nên đa thức bậc $d$ chỉ đủ bậc cho nhiều nhất $d$ nghiệm. Đó là **định lý Lagrange** về đa thức. Định lý đúng khi số ghế là số nguyên tố. Ở bàn tám ghế ta vẫn tách được một nghiệm ra. Nhưng nghiệm tiếp theo chưa chắc là nghiệm của phần còn lại, vì ở đó tích có thể bằng $0$ mà không thừa số nào bằng $0$.

::: {.verse}
**Hai chiếc đĩa**

| Bình phương thì có hai người:
| Ghế đầu, ghế cuối, bà cười bưng ra.
| Bàn năm, bàn bảy, mười ba,
| Lần nào cũng đúng, có mà sai đâu.
| Hôm nay bàn tám, trước sau
| Bốn người chờ bánh, nhìn nhau ngỡ ngàng.
| Trên khay hai đĩa sẵn sàng,
| Còn hai người nữa, mắt càng mở to.
:::

## Nhiều nhất chưa phải là đúng bằng

Oliver kết luận rằng khi số ghế là số nguyên tố thì phương trình nào có $x^2$ cũng cần hai chiếc đĩa. Alice liền nối từng số của bàn bảy ghế với bình phương của số ấy.

![Hình 3. Bảy ghế, mỗi số có một mũi tên đi đến bình phương của mình. Hai mũi tên đến 1, hai đến 2 và hai đến 4. Không mũi tên nào đến 3, 5 hay 6.](figs/03-vi.svg)

Phương trình $x^2\equiv2$ có hai nghiệm là $3$ và $4$. Phương trình $x^2\equiv0$ chỉ có một. Còn $x^2\equiv3$ thì không có nghiệm nào, dù $7$ là số nguyên tố. Định lý nói "nhiều nhất". Vậy bà Domgrun không bao giờ phải bưng lên quá hai chiếc đĩa. Có khi bà lại phải bưng cả hai xuống.

Cái bẫy thứ hai nằm ngay ở chữ "bậc". Ở bàn bảy ghế, $7x^3+x^2-1$ cũng chính là $x^2-1$, vì $7x^3$ luôn ngồi ghế $0$. Bậc là số mũ lớn nhất mà số đứng trước không biến mất theo môđun.

Định lý này còn giúp sửa những tin nhắn bị hỏng. Giả sử Alice muốn báo cho bà Domgrun hai con số $3$ và $2$ qua chiếc ống nói thông từ phòng ăn xuống bếp. Hai bà cháu đã hẹn nhau cách làm. Từ hai số $a$ và $b$, họ lập quy tắc bậc nhiều nhất là $1$, tức là có dạng $ax+b$, rồi Alice đọc các giá trị tại $x=0,1,2,3,4$, tính theo bảy ghế. Với $3x+2$ thì đó là $2,5,1,4,0$. Ống nói kêu rè rè, và bà Domgrun nghe thành $2,5,6,4,0$.

![Hình 4. Năm giá trị bà Domgrun nghe được. Bốn giá trị theo đúng quy tắc 3x + 2 ở bàn bảy ghế, một giá trị thì không. Vòng nét đứt là chỗ đúng của giá trị ấy.](figs/04-vi.svg)

Trong năm giá trị có nhiều nhất một giá trị sai, nên bà Domgrun tìm một quy tắc $ax+b$ đi qua được bốn giá trị. Liệu có hai quy tắc như thế không? Mỗi quy tắc chỉ trượt một giá trị, nên cả hai sẽ cùng đi qua ít nhất ba giá trị. Nhưng hiệu của hai quy tắc có bậc nhiều nhất là $1$, tức là có nhiều nhất một nghiệm. Hai quy tắc khác nhau chỉ gặp nhau ở một chỗ, không thể ở ba chỗ. Vậy chỉ có $3x+2$ là hợp, và bà có được hai con số. Đĩa CD bị xước hay mã QR bị bẩn trên tấm vé cũng được đọc theo một cách tương tự.

## Tích của tất cả các ghế

Ăn bánh xong, bà Domgrun còn phải dọn chiếc bàn mười ba ghế. "Cháu nhân hết các số từ $1$ đến $12$ đi," bà bảo Oliver, "rồi cho bà biết chia cho mười ba thì còn dư mấy." Tích ấy viết là $12!$, đọc là "mười hai giai thừa", và bằng $479\,001\,600$. Oliver bắt tay vào nhân. Alice thì chỉ đi tìm những cặp gỡ được cho nhau.

![Hình 5. Mười ba ghế. Mỗi đoạn thẳng nối hai số có tích bằng 1. Chỉ 1 và 12 không có bạn nào ngoài chính mình.](figs/05-vi.svg)

Ta có $2\cdot7=14$, $3\cdot9=27$, $4\cdot10=40$, $5\cdot8=40$ và $6\cdot11=66$, tích nào cũng hơn một bội của $13$ đúng $1$ đơn vị. Còn lại những ai? Số tự gỡ được cho mình thì có $x^2\equiv1$. Đó lại là câu hỏi chia bánh, và với số nguyên tố thì chỉ có $1$ và $12$. Do đó $12!\equiv1\cdot12=12\equiv-1\pmod{13}$. Lập luận y như thế cho ta $(p-1)!\equiv-1\pmod p$ với mọi số nguyên tố $p$. Đó là **định lý Wilson**.

| Số ghế $n$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số dư của $(n-1)!$ | 2 | 4 | 0 | 6 | 0 | 0 | 0 | 10 | 0 | 12 |

"Vậy là có cách thử rồi," Oliver nói. "Ra ghế cuối cùng thì số ấy nguyên tố, không ra thì không phải." Cậu nói đúng, đúng cả hai chiều. Nếu $n$ có một ước $d$ nằm giữa $1$ và $n$ thì $d$ là một trong các thừa số của $(n-1)!$. Vậy tích là bội của $d$. Nếu ra ghế cuối cùng thì tích kém một bội của $n$ đúng $1$ đơn vị. Mà $n$ là bội của $d$, nên tích cũng kém một bội của $d$ đúng $1$ đơn vị. Hai điều ấy không thể cùng đúng.

Cậu đi thử số $101$. Việc ấy mất gần một trăm phép nhân. Alice đem $101$ chia cho $2$, $3$, $5$, $7$, không thấy chia hết, và biết ngay đó là số nguyên tố, vì nếu $101$ là tích của hai số lớn hơn $1$ thì một trong hai phải nhỏ hơn $11$. Lúc ấy Oliver mới nhân đến số $14$, còn trà của cậu đã nguội.

## Con đường đã đi

![Hình 6. Từ miếng bánh đến định lý Wilson.](figs/06-vi.svg)

Bà Domgrun lấy thêm hai chiếc đĩa nữa. Bực quá, bà rửa đĩa hai lượt rồi mới bưng lên.

::: {.verse}
**Hai người còn lại**

| Số hai cặp với bảy,
| Chín thì ba đã mời,
| Mười thì theo số bốn,
| Tám với năm sánh đôi.
|
| Sáu nắm tay mười một,
| Còn lại hai người thôi:
| Một và mười hai đó,
| Mình với mình mà chơi.
:::

Ông khách ngồi ghế $3$ không muốn mất phần bánh khi chiếc bàn bảy ghế được dọn ra trở lại. Thế là ông xin bánh theo phương trình $x^2\equiv2$, và ở bàn ấy thì ông đúng, vì $9$ là $2$ cộng một vòng. "Thế nếu bàn có bốn mươi chín ghế?" giáo sư hỏi, dù ông chỉ tình cờ đi ngang qua. Ở bàn ấy $9$ vẫn là $9$, và ông khách sai mất bảy ghế. Nhưng ông cũng không sai nhiều lắm. Một nghiệm gần đúng, liệu có sửa cho đúng hẳn được không?

## Bí mật toán học

> **Bậc.** Bậc của một đa thức modulo $n$ là số mũ lớn nhất có hệ số khác $0$ modulo $n$.
>
> **Tách nghiệm.** Nếu $f(a)\equiv0\pmod n$ thì có đa thức $g$ bậc nhỏ hơn một đơn vị sao cho $f(x)\equiv(x-a)g(x)\pmod n$.
>
> **Định lý Lagrange về đa thức.** Cho $p$ là số nguyên tố. Một đa thức bậc $d$ modulo $p$ có nhiều nhất $d$ nghiệm modulo $p$.
>
> **Tất cả các ghế cùng lúc.** Theo định lý Fermat nhỏ, $x^{p-1}-1$ có các nghiệm $1,2,\dots,p-1$, nhiều đến mức tối đa. Tách lần lượt hết các nghiệm ấy thì chỉ còn số $1$. Do đó $x^{p-1}-1\equiv(x-1)(x-2)\cdots(x-(p-1))\pmod p$. Thay $x=0$, ta lại được định lý Wilson.
>
> **Định lý Wilson.** Với $n\ge2$, $(n-1)!\equiv-1\pmod n$ khi và chỉ khi $n$ là số nguyên tố.

Cách đọc các ký hiệu: $f(x)$ đọc là "f của x" và chỉ một đa thức, còn $f(a)$ là giá trị của đa thức khi thay $x$ bằng $a$. Hệ số là con số đứng trước một lũy thừa. Ký hiệu $n!$ là tích $1\cdot2\cdots n$, và các dấu chấm cho biết mọi số ở giữa cũng là thừa số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhiều nhất $d$ nghiệm | Bà Domgrun và hai chiếc đĩa | Biết khi nào không còn nghiệm nào nữa |
| Tách nghiệm | Mỗi nghiệm mang đi một bậc | Biết vì sao không thể có thêm |
| Ước của 0 | Người khách thứ ba ở bàn tám ghế | Thấy định lý dừng lại ở đâu |
| Ít giá trị cũng đủ định ra quy tắc | Chiếc ống nói kêu rè rè | Sửa một tin nhắn hỏng |
| Định lý Wilson | Một và mười hai không có bạn | Biết tích của tất cả các ghế |

## Thử nghĩ xem

1. Tìm mọi nghiệm của $x^2+x$ ở bàn bảy ghế và ở bàn sáu ghế. Vì sao ở bàn sáu ghế có nhiều hơn hai nghiệm?
2. Ở bàn sáu ghế, những $x$ nào có $x^3\equiv x$? Điều này có trái với định lý Lagrange không?
3. Chia $18!$ cho $19$ thì dư mấy? Còn $17!$ thì sao?

::: {.answers}
**Lời giải.** 1. $x^2+x=x(x+1)$. Ở bàn bảy ghế, tích này bằng $0$ khi $x$ là $0$ và $6$. Ở bàn sáu ghế, tích bằng $0$ khi $x$ là $0$, $2$, $3$ và $5$, vì $2\cdot3=6$, $3\cdot4=12$ và $5\cdot6=30$ đều trọn vòng. Sáu không phải số nguyên tố, nên tích có thể bằng $0$ mà không thừa số nào bằng $0$. 2. Cả sáu số. Đa thức $x^3-x$ có bậc $3$ và có sáu nghiệm. Điều này không trái với định lý, vì định lý chỉ nói về số nguyên tố. 3. $19$ là số nguyên tố, nên $18!\equiv-1\equiv18$. Vì $18!=17!\cdot18$ và $18\equiv-1$ nên $-17!\equiv-1$, tức là $17!\equiv1$.
:::

## Ghi chú lịch sử

**Định lý và ông thẩm phán.** John Wilson là sinh viên giỏi nhất khóa của mình ở Cambridge. Về sau ông theo nghề luật và trở thành thẩm phán. Người đầu tiên công bố định lý mang tên ông là Edward Waring. Waring ghi Wilson là tác giả và không đưa ra chứng minh. Gần như chắc chắn Wilson chỉ đoán ra từ một số ví dụ. Năm 1773 Lagrange chứng minh được định lý, và ông chỉ ra luôn chiều ngược lại mà Oliver đã nhận thấy: ra ghế cuối cùng thì số ấy nguyên tố. Có vẻ Leibniz còn biết kết quả này trước tất cả những người kia.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Wilson", MacTutor History of Mathematics Archive.*

**Chia hết những hai lần.** Với số nguyên tố $p$, số $(p-1)!+1$ là bội của $p$. Thỉnh thoảng số ấy còn là bội của $p\cdot p$, và khi đó $p$ được gọi là số nguyên tố Wilson. Số đầu tiên là $5$, vì $4!+1=25$. Hai số tiếp theo là $13$ và $563$. Năm 2012, Edgar Costa, Robert Gerbicz và David Harvey công bố kết quả dò tìm qua mọi số nguyên tố cho đến $20\,000\,000\,000\,000$. Họ không gặp số thứ tư. Có số thứ tư hay không thì lúc ấy chưa ai biết, và dò đến một giới hạn nào đó thì không trả lời được câu hỏi này.

*Nguồn: Edgar Costa, Robert Gerbicz và David Harvey, "A search for Wilson primes", arXiv 1209.3436, 2012.*
