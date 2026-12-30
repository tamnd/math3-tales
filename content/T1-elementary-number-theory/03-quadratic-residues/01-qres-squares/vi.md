---
title: Một nửa số cổng không mở
form: 2
quote: "Tôi trả tiền cho mười hai tiếng cót két. Bác thợ mộc còn thiếu tôi sáu tiếng."
by: "Gunnakarr, trong một lá thư chưa gửi"
---

Trong mười hai cánh cổng của bác Gunnakarr có sáu cánh còn mới tinh, và bác chẳng lấy gì làm vui. Bác là người chăn dê ở Đồi Chuông, cao và gầy, quấn quanh cổ một chiếc khăn dài đến chừng ba mươi vòng. Ban đêm, đàn dê của bác ngủ trong một cái hang. Gian đầu tiên của hang tên là gian 13. Trong đó có mười hai cánh cổng mang số từ 1 đến 12, sau mỗi cánh là một ổ rơm khô.

Không ai mở những cánh cổng này bằng tay. Người ta gọi một số vào trong gian. Hang nhân số ấy với chính nó, bỏ bớt từng cụm mười ba cho đến khi không bỏ được nữa, rồi đáp lại phần còn thừa. Cánh cổng mang đúng số đó liền mở ra. Cô bé Alice gọi $5$. Năm lần năm là $25$, bớt đi một lần mười ba còn $12$. "Mười hai," hang đáp, và cổng 12 kêu cót két.

![Hình 1. Alice gọi 5. Tiếng vọng là phần còn lại của 25 khi bỏ đi một lần mười ba, và cổng 12 mở.](figs/01-vi.svg)

Thế nhưng bao nhiêu năm nay, có sáu cánh cổng chưa mở lần nào. Bác thợ mộc đã tra dầu bản lề hai lượt và gửi đến hai tờ hóa đơn. Lỗi ở bản lề, hay chỉ vì chưa ai gọi trúng số?

## Mười hai lần gọi

Một buổi tối, Alice và Oliver gọi lần lượt tất cả các số từ 1 đến 12 rồi ghi lại tiếng vọng.

| Số gọi | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tiếng vọng | 1 | 4 | 9 | 3 | 12 | 10 | 10 | 12 | 3 | 9 | 4 | 1 |

Gọi số lớn hơn cũng không được thêm gì. Số $18$ là một vòng $13$ rồi thêm $5$, nên tiếng vọng của $18$ chính là tiếng vọng của $5$.

Oliver đã tưởng mười hai người gọi sẽ mở mười hai cổng, mỗi người một cổng, như mỗi chiếc mũ có một cái móc. Nhưng hãy đọc hàng thứ hai từ cả hai đầu: đọc xuôi hay đọc ngược đều như nhau. Tiếng vọng nào cũng xuất hiện hai lần. Vì thế sáu cổng có hai người gọi, còn sáu cổng kia không có ai.

![Hình 2. Mười hai cánh cổng. Dưới mỗi cổng mở là hai người gọi được cổng ấy. Các cổng 2, 5, 6, 7, 8 và 11 không có ai.](figs/02-vi.svg)

Số của những cổng mở được có một tên riêng. Cho $p$ là một số nguyên tố lẻ. Lấy một bình phương chia cho $p$. Nếu số dư khác $0$, ta gọi số dư ấy là một **thặng dư bậc hai** modulo $p$. ("Modulo $p$" nghĩa là ta chia cho $p$ và chỉ nhìn số dư. "Thặng dư" là cách nói trang trọng của "phần thừa", còn "bậc hai" nhắc rằng đây là phần thừa của một bình phương. Nhiều sách còn gọi các số này là số chính phương modulo $p$.) Những số khác $0$ mà không bình phương nào cho số dư ấy là các **phi thặng dư bậc hai**. Modulo $13$, các thặng dư bậc hai là $1$, $3$, $4$, $9$, $10$ và $12$. Gọi $13$ thì tiếng vọng là $0$. Không có cổng nào mang số $0$, và $0$ không thuộc nhóm nào trong hai nhóm.

## Vì sao hai người gọi chung một cổng

Hãy xem hai người gọi $5$ và $8$. (Ở đây ai gọi số thì là người gọi, kể cả một con dê.) Họ là một đôi, vì $8=13-5$. Ta tính bình phương của $8$ theo cách viết này:

$$(13-5)^2=13\cdot13-2\cdot13\cdot5+5^2.$$

Hai phần đầu gồm toàn những cụm mười ba, và hang bỏ chúng đi. Chỉ còn lại $5^2$. Với mọi người gọi $x$ trong mọi gian $p$, chuyện cũng xảy ra như thế: bình phương của $p-x$ và của $x$ chỉ hơn kém nhau những phần có chứa $p$. Trên mặt đồng hồ $13$ vạch, hai người gọi ấy đối xứng nhau: một người đứng trước vạch $0$ bao xa thì người kia đứng sau vạch $0$ bấy nhiêu. Ta viết $-5$ thay cho $8$, và phép bình phương quên mất dấu trừ.

![Hình 3. Mặt đồng hồ 13 vạch. Mỗi đoạn thẳng nối hai người gọi x và 13 − x, trên đoạn thẳng ghi tiếng vọng chung của họ.](figs/03-vi.svg)

Mười hai người gọi chia thành sáu đôi, nên có nhiều nhất sáu tiếng vọng. Bác thợ mộc cứ giữ lấy lọ dầu.

Nhưng lập luận còn một chỗ hở. Sao hai đôi khác nhau lại không thể có chung một tiếng vọng? Nếu có, số cổng mở được còn ít hơn nữa. Hãy nhìn lại $8$ và $5$. Bình phương của hai số chia cho $13$ có cùng số dư, nên hiệu của hai bình phương gồm toàn những cụm mười ba. Mà hiệu hai bình phương thì luôn viết được thành một tích:

$$8^2-5^2=(8-5)\cdot(8+5)=3\cdot13.$$

Bây giờ lấy hai người gọi $x$ và $y$ bất kỳ có cùng tiếng vọng, trong đó $x$ lớn hơn. Khi ấy $13$ là ước của $(x-y)(x+y)$. Số $13$ lại là số nguyên tố, và số nguyên tố đã là ước của một tích thì phải là ước của một trong các thừa số. (Đây là một tính chất có từ lâu của số nguyên tố. Ta mượn dùng, không chứng minh ở đây.) Số $13$ không thể là ước của $x-y$, vì hiệu này là một số từ $1$ đến $11$. Như vậy $13$ là ước của $x+y$. Tổng này nhỏ hơn $26$, nên chỉ có thể đúng bằng $13$. Người gọi thứ hai không thể là ai khác ngoài người đối xứng.

Mỗi cổng mở được có hai người gọi, không bao giờ nhiều hơn, nên mười hai người gọi mở đúng sáu cổng. Về số $13$, ta chỉ dùng một điều: đó là một số nguyên tố lẻ. Ở gian 7 có ba cổng mở, ở gian 19 có chín cổng, và ở mọi gian $p$ có đúng một nửa của $p-1$ cổng. Muốn tìm ra chúng, chỉ cần gọi nửa đầu của dãy số.

![Hình 4. Cổng của bảy gian. Trong mỗi hàng, đúng một nửa số hình tròn được tô kín.](figs/04-vi.svg)

::: {.verse}
**Hóa đơn của bác thợ mộc**

| Cổng hai tôi đã tra dầu,
|     Cổng năm tôi đẩy, ê đầu mỏi vai.
| Sáu rồi đến bảy trơ hoài,
|     Tám cùng mười một ngủ dài không nghe.
|
| Suốt đêm tay cóng, tai tê,
|     Chín đồng, xin bác chớ chê là nhiều.
| Bản lề tốt, gỗ thẳng đều,
|     Chỉ là chưa có ai kêu trúng tên.
:::

## Gian có một cổng bốn người gọi

Nếu cỡ của gian không phải là số nguyên tố thì sao? Cao hơn một chút trên đồi có gian 15, mà $15$ là $3\cdot5$. Ở đó, cổng 4 mở cho $2$ và cho người đối xứng là $13$. Nhưng cổng ấy còn mở cho cả $7$ và $8$.

Hãy thử lập luận vừa rồi với $7$ và $2$. Tích là $(7-2)(7+2)=5\cdot9=45$, và $15$ là ước của $45$. Thế nhưng $15$ không là ước của $5$, cũng không là ước của $9$. Số $15$ lấy số $5$ ở thừa số này và số $3$ ở thừa số kia. Số nguyên tố không làm vậy được, vì không tách ra thành mảnh.

| Gian | Người gọi nguyên tố cùng nhau với cỡ của gian | Các cổng họ mở được | Số người gọi mỗi cổng ấy |
|---|---|---|---|
| 13 | 1 đến 12 | 1, 3, 4, 9, 10, 12 | 2 |
| 15 | 1, 2, 4, 7, 8, 11, 13, 14 | 1, 4 | 4 |

Hai số nguyên tố cùng nhau là hai số không có ước chung nào ngoài $1$. Trong gian 15, tám người gọi này chỉ mở được hai trong tám cổng mang chính những số của họ. Đó là một phần tư, không phải một nửa. Sáu người còn lại, $3$, $5$, $6$, $9$, $10$ và $12$, có chung với $15$ ước $3$ hoặc $5$. Họ mở các cổng 6, 9 và 10, mỗi cổng hai người, và ta tạm để họ sang một bên.

![Hình 5. Tám người gọi trong gian 15. Bốn người đến cổng 1, bốn người đến cổng 4, còn các cổng 2, 7, 8, 11, 13 và 14 không có ai. Tranh không vẽ những cổng có ước chung với 15.](figs/05-vi.svg)

## Khi ta nhân các cổng với nhau

Trở lại gian 13, Oliver muốn hỏi: biết cổng này rồi thì có đoán được cổng kia không? Cổng 3 mở, cổng 4 mở. Còn cổng $3\cdot4=12$? Người gọi được cổng $3$ là $4$, người gọi được cổng $4$ là $2$. Khi ấy $4\cdot2=8$ gọi được cổng $12$. **Mở nhân mở ra mở**: chỉ cần nhân hai người gọi.

Cổng 3 mở, cổng 2 không mở. Còn cổng 6? Muốn trả lời, ta phải biết chia. Modulo $13$ ta chia được cho $4$, vì $4\cdot10=40$ chia cho $13$ dư $1$: chia cho $4$ tức là nhân với $10$. Bây giờ giả sử có người mở được cổng 6. Lấy số của người ấy chia cho $4$, vì $4$ gọi được cổng 3. Khi đó tiếng vọng $6$ được chia cho tiếng vọng $3$, còn $2$, và ta có một người gọi được cổng 2. Nhưng cổng 2 không có ai gọi được. Do đó **mở nhân đóng ra đóng**.

Còn đóng nhân đóng? Oliver tin chắc rằng hai cái dở nhân nhau thì phải ra một cái dở hơn. Ta hãy nhân cả mười hai số với $2$, một số đóng. (Số đóng nào khác cũng dùng được.) Không có hai kết quả nào trùng nhau, vì ta luôn chia ngược lại được cho $2$. Mười hai số chỉ đổi chỗ cho nhau. Mở nhân đóng ra đóng, nên sáu số mở rơi vào sáu chỗ đóng. Cả gian chỉ có sáu chỗ đóng, và thế là hết chỗ. Sáu số đóng chỉ còn cách vào những chỗ mở.

![Hình 6. Nhân đôi mọi số của gian 13. Các số mở chiếm hết chỗ đóng, nên các số đóng phải vào chỗ mở.](figs/06-vi.svg)

Vậy **đóng nhân đóng ra mở**. Chẳng hạn $2\cdot5=10$, và $10$ là tiếng vọng của $6$. Quy tắc này đúng được là nhờ hai chữ "một nửa". Trong gian 15, số cổng mở quá ít, không lấp đầy được các chỗ đóng, và ở đó cả $2$, $7$ lẫn $2\cdot7=14$ đều đóng.

Bây giờ hãy bắt đầu từ $1$ và nhân đôi liên tiếp: $1$, $2$, $4$, $8$, $3$, $6$, $12$, $11$, $9$, $5$, $10$, $7$, và bước tiếp theo lại về $1$. Vòng này đi qua đủ mười hai số. Một số làm được như vậy gọi là **căn nguyên thủy**, và số nguyên tố nào cũng có căn nguyên thủy. (Lý do dài hơn, nên ta chỉ mượn kết quả.) Mỗi bước là một phép nhân với một số đóng, nên dọc theo cả vòng các cổng lần lượt là mở, đóng, mở, đóng. Những cổng mở là những bước chẵn.

![Hình 7. Vòng các lũy thừa của 2 modulo 13. Các bước chẵn là các cổng mở.](figs/07-vi.svg)

## Biết vậy để làm gì?

Thỉnh thoảng bác Gunnakarr xếp đàn dê thành hình vuông, có bao nhiêu hàng thì mỗi hàng có bấy nhiêu con. Bác tự hỏi: có đàn nào như thế mà khi đi qua lối hẹp thành từng hàng mười ba con thì cuối cùng thừa ra năm con không? Ta có thể thử với $9$ con, rồi $16$, rồi $25$, và cứ thử cho đến già. Nhưng $5$ là số của một cổng đóng. Không bình phương nào chia cho $13$ dư $5$, dù lớn đến đâu. Viết bằng ký hiệu, với $x$ con dê trong mỗi hàng của hình vuông và $y$ hàng mười ba đầy đủ, phương trình $x^2-13y=5$ không có nghiệm nguyên. Sáu con số mở đã trả lời xong một câu hỏi về vô số đàn dê.

## Con đường đã đi

![Hình 8. Các bước của câu chuyện.](figs/08-vi.svg)

::: {.verse}
**Sáu đôi**

| Số năm và số tám
| Đứng đối nhau trên vòng,
| Cùng gọi một cánh cổng,
| Dấu trừ coi như không.
|
| Mười ba không chịu vỡ,
| Nằm gọn một bên thôi,
| Nên ngoài năm và tám
| Không còn ai chung đôi.
|
| Sáu đôi, sáu cổng mở,
| Sáu cổng kia đứng ì.
| Bản lề không có lỗi,
| Trả tiền bác thợ đi!
:::

Gian 13 nhỏ, chỉ cần gọi sáu lần. Nhưng trên cao có một gian với hơn một triệu cánh cổng, mà bác Gunnakarr chỉ có một cái cổ họng. Có cách nào nghe ra một cánh cổng có bao giờ mở hay không, mà không phải gọi hết nửa gian?

## Bí mật toán học

> **Thặng dư bậc hai.** Cho $p$ là một số nguyên tố lẻ và $a$ là một số không chia hết cho $p$. Nếu $x^2\equiv a\pmod p$ có nghiệm thì $a$ là một thặng dư bậc hai modulo $p$. Nếu không có nghiệm thì $a$ là một phi thặng dư bậc hai.
>
> **Đúng một nửa.** Trong các số $1,2,\dots,p-1$ có đúng $\frac{p-1}{2}$ thặng dư bậc hai và $\frac{p-1}{2}$ phi thặng dư bậc hai. Mỗi thặng dư bậc hai có đúng hai căn, là $x$ và $-x$. Các thặng dư bậc hai là số dư của $1^2,2^2,\dots,\left(\frac{p-1}{2}\right)^2$.
>
> **Tích.** Tích của hai thặng dư bậc hai là một thặng dư bậc hai. Tích của một thặng dư và một phi thặng dư là một phi thặng dư. Tích của hai phi thặng dư là một thặng dư bậc hai.
>
> **Thứ tự.** Nếu $g$ là một căn nguyên thủy modulo $p$ thì $g^k$ là thặng dư bậc hai khi và chỉ khi $k$ chẵn.

Ký hiệu $x^2\equiv a\pmod p$ đọc là "$x^2$ đồng dư với $a$ modulo $p$", nghĩa là $x^2$ và $a$ có cùng số dư khi chia cho $p$. Trên mặt đồng hồ, $-x$ và $p-x$ là cùng một vạch.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thặng dư bậc hai | Cánh cổng mà một bình phương mở được | Biết phương trình $x^2\equiv a$ nào có nghiệm |
| Hai căn | Hai người đối xứng trên mặt đồng hồ | Thấy rằng chỉ cần gọi một nửa |
| Đúng một nửa | Mười hai người gọi, sáu cổng | Biết có bao nhiêu mà chưa cần biết những số nào |
| Tích của các cổng | Sáu chỗ đóng đã bị chiếm hết | Biết về một cổng nhờ các thừa số |
| Chỗ hỏng | Bốn người gọi một cổng của gian 15 | Nhớ hỏi trước xem cỡ của gian có là số nguyên tố |

## Thử nghĩ xem

1. Hãy gọi ba lần trong gian 7. Những cổng nào mở?
2. Trong gian 17, gọi $6$ thì cổng 2 mở. Còn ai mở được cổng ấy? Cổng 8 có mở không?
3. Trong gian 15, hãy tìm tất cả những người gọi được cổng 1. Với $4$ và $1$, lập luận dùng số nguyên tố hỏng ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Gọi $1$, $2$ và $3$ thì tiếng vọng là $1$, $4$ và $2$, nên các cổng 1, 2 và 4 mở. 2. Người đối xứng là $11$, vì $17-6=11$. Và $8=2\cdot2\cdot2$ là tích của những cổng mở, nên cổng 8 mở. 3. Những người gọi là $1$, $4$, $11$ và $14$. Tích $(4-1)(4+1)=3\cdot5$ chia hết cho $15$, nhưng số $3$ nằm ở một thừa số, số $5$ nằm ở thừa số kia.
:::

## Ghi chú lịch sử

**Cái tên từ đâu ra.** Jeff Miller sưu tầm những lần xuất hiện đầu tiên của các từ toán học. Theo ông, thuật ngữ thặng dư bậc hai do Leonhard Euler đưa ra trong một bài báo đề năm 1754 và 1755. Thuật ngữ phi thặng dư có trong một bài của Euler đề năm 1758 và 1759, nhưng Miller viết thêm rằng có thể thuật ngữ này đã có từ trước. Cũng có thể những cánh cổng đóng được đặt tên muộn hơn những cánh cổng mở vài năm. Một nửa các số đã phải chờ một cái tên, và cái tên ấy chỉ nói chúng không phải là gì.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (Q)", MacTutor History of Mathematics.*

**Bức tường làm tan tiếng vọng.** Trong thập niên 1970, Manfred Schroeder công bố hai bài báo về những bức tường hắt âm thanh ra mọi hướng. Một kiểu tường gồm nhiều rãnh hẹp cạnh nhau, và độ sâu của rãnh đi theo các bình phương: lấy $0$, $1$, $2$ và tiếp tục như thế, bình phương lên rồi giữ lại số dư. Với $7$, ta được hàng $0$, $1$, $4$, $2$, $2$, $4$, $1$. Người ta dùng những bức tường như vậy trong phòng hòa nhạc và nhà hát để tiếng vọng thừa yếu đi mà âm thanh vẫn ở lại trong phòng. Từ chỗ thứ hai trở đi, hàng số ấy đọc xuôi hay đọc ngược cũng như nhau, giống trong hang.

*Nguồn: Yifan Zhu và các tác giả khác, "Ultra-thin Acoustic Metasurface-Based Schroeder Diffuser", arXiv 1701.08908, 2017.*
