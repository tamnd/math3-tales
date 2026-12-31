---
title: Từng sợi bấc một
form: 2
quote: "Đi từ vạch không đến vạch một, tôi leo đúng một gang. Bao năm nay chẳng ai hỏi tôi câu nào."
by: "Sợi bấc số một, trong lần đầu tiên được trò chuyện"
---

Alice áp thanh gỗ lên tường, xoay cho đến khi nó chạm đường cong ánh sáng ở vạch $0{,}5$, còn ở mọi chỗ khác thì nằm dưới đường cong. Đầu dưới của thanh gỗ chạm sàn đúng ở vạch $0$. Vậy trên quãng từ vạch $0$ đến vạch $0{,}5$, thanh gỗ lên được $2$ gang, tính ra $4$ gang cho mỗi quãng dài $1$ trên sàn. Độ dốc của đường cong ở vạch $0{,}5$ là $4$.

Bên cạnh cô, bác giữ đèn cứ vặn một sợi bấc lên rồi lại vặn xuống. "Bác có vô số sợi thế này," bác nói, "sợi nào bác cũng nhớ mặt. Sao cháu không hỏi chúng xem?"

## Các sợi bấc trả lời

Vẫn là ngọn đèn đầu tiên, sợi nào cũng mang nhãn $1$, đường cong là $\frac1{1-x}$. Khi chỉ có sợi số $n$ cháy, trên tường hiện ra đường cong $x^n$, và độ dốc của đường ấy ở vạch $x$ là $nx^{n-1}$. Độ dốc chính là đạo hàm, và đây là quy tắc quen thuộc: $x^3$ có đạo hàm $3x^2$. Như vậy có thể hỏi từng sợi bấc về độ dốc ở vạch $0{,}5$. Mỗi lần bác giữ đèn chỉ để một sợi cháy, còn Alice ghi lại câu trả lời.

| Sợi bấc | Đường cong | Độ dốc | Ở vạch 0,5 | Cộng dồn |
|---:|---|---|---:|---:|
| 0 | $1$ | $0$ | 0 | 0 |
| 1 | $x$ | $1$ | 1 | 1 |
| 2 | $x^2$ | $2x$ | 1 | 2 |
| 3 | $x^3$ | $3x^2$ | 3/4 | 2,75 |
| 4 | $x^4$ | $4x^3$ | 1/2 | 3,25 |
| 5 | $x^5$ | $5x^4$ | 5/16 | 3,56 |

Hỏi đến sợi số $10$, tổng là $3{,}98$, đến sợi số $20$ thì tổng là $4{,}0000$. Các sợi bấc trả lời khớp với thanh gỗ. Có vẻ như ta được phép tính độ dốc theo từng sợi bấc một.

![Hình 1. Thanh gỗ chạm đường cong ở vạch 0,5 và chạm sàn ở vạch 0. Trên nửa đơn vị ấy nó lên 2 gang.](figs/01-vi.svg)

![Hình 2. Bốn sợi bấc, mỗi sợi một mình trên tường. Đoạn thẳng ngắn cho thấy độ dốc ở vạch 0,5. Sợi số 0 không vẽ, vì chỉ là một đường nằm ngang.](figs/02-vi.svg)

Sáu dòng với một kết cục đẹp chưa phải là chứng minh. Với một tổng có số hạng cuối thì quy tắc đã quen: độ dốc của tổng bằng tổng các độ dốc. Với tổng vô hạn, quy tắc ấy có thể hỏng.

Lấy làn sóng $\sin x$. Ở vạch $0$, sóng này bắt đầu với độ dốc $1$. Làn sóng $\frac{\sin(nx)}n$ thấp hơn $n$ lần mà chạy nhanh gấp $n$ lần, nên ở vạch $0$ độ dốc cũng là $1$. Bây giờ ta lập một tổng. Phần góp đầu tiên là sóng số $1$, mỗi phần góp sau là hiệu của làn sóng kế tiếp và làn sóng ngay trước. Như thế độ cao sau $n$ phần góp đúng bằng sóng số $n$. Sóng này cao nhiều nhất $\frac1n$ gang, nên tổng vô hạn là một đường nằm ngang có độ dốc $0$. Nhưng ở vạch $0$, phần góp đầu tiên có độ dốc $1$, mỗi phần góp sau có độ dốc $1-1=0$. Các độ dốc cộng lại được $1$, còn tổng lại có độ dốc $0$.

![Hình 3. Các làn sóng số 1, số 3 và số 9. Mỗi làn sóng là độ cao của tổng sau chừng ấy phần góp. Sóng thấp dần, mà ở vạch 0 làn nào cũng bắt đầu với độ dốc 1.](figs/03-vi.svg)

Thế là một sai số nhỏ về độ cao có thể giấu một sai số lớn về độ dốc. Với diện tích thì không có chuyện ấy.

## Tính diện tích trước

Như ở câu chuyện trước, hãy chăng dây thừng ở vạch $r$ bên trong vòng sáng, rồi thắp đủ số sợi bấc để phía trong dây không ai đọc thiếu quá một sợi tóc. Khi đó diện tích giữa sàn và đường cong, tính từ vạch $0$ đến một vạch $x$ phía trong dây, sai bao nhiêu? Phần còn thiếu nằm trong một dải cao nhiều nhất một sợi tóc và dài nhiều nhất $r$. Vậy diện tích còn thiếu nhiều nhất bằng một sợi tóc nhân với $r$.

Lấy $11$ sợi bấc và các vạch từ $0$ đến $0{,}5$. Độ cao thiếu nhiều nhất $\frac1{1024}$ gang, nên diện tích thiếu nhiều nhất $\frac1{2048}$. Sợi tóc càng mảnh thì số này càng nhỏ, nhỏ bao nhiêu tùy ý.

Mà với một số hữu hạn sợi bấc, diện tích của tổng bằng tổng các diện tích. Diện tích dưới đường $c_nx^n$ từ vạch $0$ đến vạch $x$ là $c_n\frac{x^{n+1}}{n+1}$, vì đó là đường cong xuất phát từ $0$ và có độ dốc $c_nx^n$. Vậy khi đủ mọi sợi bấc, diện tích là

$$c_0x+c_1\frac{x^2}2+c_2\frac{x^3}3+c_3\frac{x^4}4+\cdots$$

Diện tích tính được theo từng sợi bấc một. (Bên trái vạch $0$ cũng có dải hẹp như thế, chỉ khác là dấu của diện tích theo quy tắc khi ta đi ngược về bên trái.)

![Hình 4. Diện tích dưới đường cong từ vạch 0 đến vạch 0,5, xếp thành từng lớp. Mỗi sợi bấc thêm một lớp, còn phần mỏng trên cùng là của các sợi về sau.](figs/04-vi.svg)

## Mượn diện tích để tìm độ dốc

Mẹo nằm ở đây. Hãy ghép độ dốc của các sợi bấc thành một ngọn đèn mới:

$$g(x)=c_1+2c_2x+3c_3x^2+4c_4x^3+\cdots$$

Ta gọi đó là *đèn độ dốc*. Với ngọn đèn đầu tiên, các nhãn của đèn độ dốc là $1,2,3,4,\ldots$. Đây cũng là một ngọn đèn như mọi ngọn khác, nên diện tích dưới đường cong của đèn này cũng tính được theo từng sợi bấc. Diện tích của các phần góp ấy từ vạch $0$ đến vạch $x$ là bao nhiêu? Gọi $t$ là một vạch bất kỳ giữa $0$ và $x$. Dưới $c_1$ là $c_1x$, dưới $2c_2t$ là $c_2x^2$, dưới $3c_3t^2$ là $c_3x^3$. Đó chính là các phần góp của ngọn đèn cũ! Chỉ thiếu mỗi $c_0$. Vậy

$$\text{diện tích dưới }g\text{ từ }0\text{ đến }x\;=\;f(x)-c_0.$$

Phần còn lại là định lý lớn của một chương trước, định lý nối diện tích với độ dốc. Khi mép phải $x$ của một diện tích di chuyển, diện tích ấy lớn lên nhanh đúng bằng độ cao của đường cong tại $x$. Muốn thế đường cong phải liên tục, mà đường cong của một ngọn đèn thì liên tục, ta đã thấy ở phía trong dây thừng. Vì vậy vế trái có độ dốc $g(x)$, còn vế phải có độ dốc của $f$. Hai vế là một, nên độ dốc của $f$ tại $x$ là $g(x)$.

Còn một lỗ hổng. Đèn độ dốc có cùng vòng sáng ấy không? Các nhãn lớn hơn trước, vì trước mỗi $c_n$ có thêm thừa số $n$. Lấy một vạch $x$ trong vòng sáng và chăng dây ở $r$, xa hơn một chút. Ở chỗ chăng dây, mọi phần góp của ngọn đèn cũ đều nằm dưới một mức $M$ nào đó. Ở vạch $x$, chúng nhỏ hơn theo thừa số $q^n$, với $q=\frac{|x|}r$ nhỏ hơn $1$. Do đó độ dốc của sợi bấc $n$, nhân với $|x|$, nhiều nhất là $M\,n\,q^n$. Ở đây $n$ lớn lên còn $q^n$ nhỏ đi. Bên nào thắng? Thử với $q=0{,}9$.

| Sợi số $n$ | 1 | 5 | 10 | 20 | 50 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| $n\cdot0{,}9^n$ | 0,90 | 2,95 | 3,49 | 2,43 | 0,26 | 0,003 |

Từ sợi $n$ sang sợi kế tiếp, mức chặn được nhân với $\frac{n+1}n\cdot0{,}9$. Kể từ sợi số $19$, thừa số này nhỏ hơn $0{,}95$, và từ đó các mức chặn giảm ít ra cũng nhanh như một chuỗi hình học. Vậy tổng của chúng hữu hạn. Với $q$ khác nhỏ hơn $1$ cũng thế, chỉ sớm hay muộn hơn. Đèn độ dốc đọc được trong cả vòng sáng.

Đèn độ dốc cũng không soi xa hơn đèn cũ. Lấy diện tích không bao giờ làm vòng sáng hẹp lại, vì mỗi phần góp chỉ nhân với $x$ rồi chia cho $n+1$. Mà diện tích của đèn độ dốc chính là đèn cũ. Vậy đèn gốc, đèn độ dốc và đèn diện tích đều có chung một $R$.

![Hình 5. Từ một ngọn đèn sang đèn độ dốc, rồi qua diện tích mà trở về.](figs/05-vi.svg)

::: {.verse}
**Hỏi riêng từng sợi**

| Hỏi riêng từng sợi bấc thôi,
| Sợi nào cũng đáp một lời rõ ngay.
| Cộng bao đáp số vào đây,
| Là ra độ dốc đường này đang lên.
| Muốn hay, diện tích làm nền,
| Dải kia càng hẹp, càng bền niềm tin.
| Rồi xê mép phải mà nhìn:
| Đà tăng là đúng số mình cần đây.
:::

## Các nhãn hiện ngay trên tường

Đèn độ dốc là một ngọn đèn, nên lại có đèn độ dốc của riêng mình, và ngọn sau nữa cũng vậy. Lấy độ dốc tức là lấy đạo hàm, và với đường cong của một chuỗi lũy thừa, ta lấy đạo hàm được bao nhiêu lần tùy thích, trong vòng sáng không có chỗ nào gãy góc.

Kèm theo đó là một món quà. Hãy tới vạch $0$. Ở đây sợi nào cũng im lặng, trừ sợi số $0$, nên độ cao là $c_0$. Với đèn độ dốc, ở vạch $0$ cũng chỉ có sợi đầu tiên lên tiếng, nên độ dốc ở đó là $c_1$. Thêm một lần đèn độ dốc nữa, ta đọc được $2c_2$, rồi $3\cdot2\,c_3$.

| Ở vạch 0 ta đo | Ta được | Vậy nhãn là |
|---|---|---|
| độ cao | $c_0$ | chính độ cao |
| độ dốc | $c_1$ | chính độ dốc |
| độ dốc của độ dốc (đạo hàm cấp hai) | $2c_2$ | số đo được chia cho $2$ |
| đạo hàm cấp ba | $6c_3$ | số đo được chia cho $6$ |
| đạo hàm cấp $n$ | $n!\,c_n$ | số đo được chia cho $n!$ |

Đường cong tự khai ra các nhãn của mình. Hai ngọn đèn treo trên vạch $0$ mà cho cùng một đường cong ở gần vạch ấy thì sợi nào cũng mang nhãn giống nhau. Điều này còn có ích theo chiều kia: dù tìm ra chuỗi của một đường cong bằng cách nào, nhờ mẹo hay nhờ tính toán vất vả, thì đó cũng là chuỗi duy nhất.

## Một diện tích chưa có tên

Bác giữ đèn dùng ngay được phần diện tích. Diện tích dưới đường cong $\frac1{1-x}$ từ vạch $0$ đến vạch $0{,}5$ là bao nhiêu? Không đa thức nào, cũng không phân thức nào có độ dốc $\frac1{1-x}$ (điều này ta tạm tin), nên lối quen là tìm một đường cong đã biết thì bị chặn. Nhưng các sợi bấc biết: diện tích của sợi số $n$ là $\frac1{(n+1)2^{n+1}}$, và tổng bắt đầu bằng

$$\frac12+\frac18+\frac1{24}+\frac1{64}+\frac1{160}+\cdots$$

Mười sợi bấc cho $0{,}693065$. Phần còn thiếu là $\frac1{11\cdot2^{11}}$ và những phần nhỏ hơn, phần sau nhiều nhất bằng nửa phần trước, nên cả thảy nhiều nhất là $\frac1{11\cdot2^{10}}$, chưa tới $0{,}0001$. Với hai mươi sợi, tổng là $0{,}6931471$, còn thiếu chưa tới $0{,}00000005$. Chương sau sẽ đặt tên cho con số này là $\ln2$, logarit tự nhiên của $2$. Vì sao hai số ấy là một, từ giờ tới lúc đó ta tạm tin.

Có một điều quy tắc này không hứa. Số $R$ giữ nguyên, nhưng hai vạch ở mép thì có thể khác đi.

| Đèn có R = 1 | Phần góp | Ở vạch 1 | Ở vạch −1 |
|---|---|---|---|
| một ngọn đèn | $\frac{x^n}{n^2}$ | đọc được | đọc được |
| đèn độ dốc của nó | $\frac{x^{n-1}}n$ | tối | đọc được |
| đèn độ dốc lần nữa | $\frac{(n-1)x^{n-2}}n$ | tối | tối |

Mỗi lần lấy độ dốc, các phần góp to lên, và một đầu có thể tối đi. Mỗi lần lấy diện tích, chúng nhỏ lại, và một đầu có thể trở nên đọc được. Bên trong vòng sáng thì không có chuyện như thế.

## Con đường đã đi

![Hình 6. Dải hẹp cho diện tích, diện tích cho độ dốc. Từ diện tích ta tới một con số, từ độ dốc ta tới các nhãn.](figs/06-vi.svg)

Sáng hôm sau, một người khách đứng ở cửa, tay cầm cuộn giấy. Trên giấy ông đã vẽ một đường cong, và ông muốn đặt một ngọn đèn chiếu đúng đường cong ấy lên tường. Từ trước đến giờ, đèn có trước, đường cong có sau. "Các nhãn thì mình đọc được ở vạch $0$," Alice nói. "Thế treo các nhãn ấy lên bấc rồi," Oliver hỏi, "đèn có vẽ lại đúng đường cong của ông ấy không?"

## Bí mật toán học

> Cho $f(x)=\sum_{n\ge0}c_nx^n$ có bán kính hội tụ $R>0$. Với $|x|<R$:
>
> $$f'(x)=\sum_{n\ge1}n\,c_n\,x^{n-1},\qquad\int_0^xf(t)\,dt=\sum_{n\ge0}\frac{c_n}{n+1}\,x^{n+1}$$
>
> Hai chuỗi này có cùng bán kính $R$. Vì thế $f$ có đạo hàm mọi cấp trong vòng sáng, và $c_n=\dfrac{f^{(n)}(0)}{n!}$. Hai chuỗi lũy thừa có cùng tổng ở gần $0$ thì có cùng các hệ số.

$f'$ là độ dốc, tức đạo hàm, $f^{(n)}$ là đạo hàm lấy $n$ lần, còn $\int_0^x$ là diện tích từ vạch $0$ đến vạch $x$, mang dấu trừ ở chỗ đường cong nằm dưới sàn hoặc khi ta đi sang trái. Chuỗi thứ nhất bắt đầu từ $n=1$, vì sợi số $0$ không có độ dốc. Quy tắc đúng ở bên trong vòng sáng. Tại $x=R$ và $x=-R$ phải thử riêng từng chuỗi. Với một chuỗi hàm khác, ta phải xem kỹ hơn. Chỉ cần chính chuỗi ấy hội tụ và chuỗi các đạo hàm hội tụ đều là đủ. Ở đây sợi dây thừng đã lo sẵn cả hai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Diện tích theo từng sợi bấc | Một dải cao bằng sợi tóc | Tính những diện tích mà không đường cong quen nào cho |
| Độ dốc theo từng sợi bấc | Diện tích của đèn độ dốc là ngọn đèn cũ | Lấy đạo hàm như với đa thức |
| Cùng một $R$ | $q^n$ co lại nhanh hơn $n$ lớn lên | Khỏi phải tìm lại vòng sáng |
| Các nhãn trên tường | Ở vạch $0$ mỗi ngọn đèn chỉ có một sợi lên tiếng | Một đường cong, một chuỗi |
| Những làn sóng | Thấp dần mà vẫn dốc | Hiểu vì sao quy tắc cần lý do |
| Mép sáng | Độ dốc có thể làm tối, diện tích có thể làm sáng | Nhớ thử lại hai đầu |

## Thử nghĩ xem

1. Tổng $1+2\cdot\frac13+3\cdot\frac19+4\cdot\frac1{27}+\cdots$ bằng bao nhiêu? Còn $\frac12+\frac24+\frac38+\frac4{16}+\cdots$?
2. Ngọn đèn đầu tiên cho $\frac1{1-x}$. Ngọn đèn nào cho $\frac2{(1-x)^3}$, và bốn nhãn đầu của nó là gì?
3. Ở vạch $0$, một đường cong có độ cao $2$, độ dốc $-1$ và đạo hàm cấp hai bằng $6$. Có một ngọn đèn vẽ ra đường cong này. Ba nhãn đầu tiên của đèn ghi gì?

::: {.answers}
**Lời giải.** 1. Tổng thứ nhất là độ dốc của $\frac1{1-x}$ tại $\frac13$, tức là $\frac1{(2/3)^2}=\frac94$. Tổng thứ hai bằng $\frac12$ nhân với độ dốc tại $\frac12$, nên là $\frac12\cdot4=2$. 2. Lấy độ dốc hai lần: được $\frac1{(1-x)^2}$, rồi $\frac2{(1-x)^3}$. Sợi số $n$ của ngọn đèn đầu tiên trở thành $n(n-1)x^{n-2}$, nên các nhãn là $2,6,12,20$. 3. $2$, $-1$ và $\frac62=3$.
:::

## Ghi chú lịch sử

**Xấu hổ vì tính quá nhiều chữ số.** Tháng 10 năm 1676, Isaac Newton viết một lá thư dài cho Henry Oldenburg. Ông kể rằng hồi trẻ ông đã dùng những chuỗi vô hạn để tính diện tích dưới một đường hypebol, rồi từ đó tính logarit. Với con số trong câu chuyện này, lá thư ghi $0{,}6931471805597$. Chỉ chữ số cuối là sai, đáng lẽ phải là $9$. Ông viết rằng ông xấu hổ không dám nói mình đã tính đến chữ số thứ bao nhiêu, vì hồi ấy ông rảnh rỗi và quá mê những phát hiện này.

*Nguồn: "Copy of a letter from Newton to Henry Oldenburg, dated 24 October 1676" (tiếng Latinh), The Newton Project.*

**Chiếc đồng hồ và chuỗi số.** Cuốn sách làm Newton bớt để tâm đến những chữ số của mình là của Nicolaus Mercator, tên khai sinh là Niklaus Kauffman. Ông từng chế một chiếc đồng hồ quả lắc dùng trên tàu biển, và nhờ đó được bầu vào Hội Hoàng gia năm 1666. Hai năm sau, ông công bố chuỗi $x-\frac{x^2}2+\frac{x^3}3-\cdots$ cho logarit của $1+x$. Năm 1682 ông sang Pháp để thiết kế hệ thống nước ở Versailles, nhưng ông bất hòa với vị bộ trưởng, và công trình không thành.

*Nguồn: "Nicolaus Mercator", MacTutor, Đại học St Andrews.*
