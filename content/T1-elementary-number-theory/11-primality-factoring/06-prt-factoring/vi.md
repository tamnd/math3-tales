---
title: Phần nhỏ hơn
form: 2
quote: "Lần nào họ cũng nói số to trước. Người ta hay khoe số to. Mà lỗ khóa của tôi thì bé."
by: "Cánh cửa trên sườn đồi"
---

Tối hôm ấy có ba người lên gặp cánh cửa, và chẳng ai chịu nói cho hai người kia biết nên làm gì. Alice ôm một hộp gạch vuông. Giáo sư Abel có trong túi một tờ giấy chỉ ghi vỏn vẹn hai chữ "có lẽ". Oliver mang theo hai đôi giày.

Trên cửa vẫn là số $2\,021\,027$, bên dưới vẫn ghi rằng mỗi tối cánh cửa chỉ nghe một câu trả lời. Từ dải giấy đầu tiên ai cũng biết đó là hợp số. Hai phần của nó thì chưa ai nói ra được. Có thể lấy từng số nguyên tố chia thử, hết số này đến số khác, cho tới khi chia hết. Với một cánh cửa nhỏ thì đó là một buổi tối dài. Với một cánh cửa lớn thì chẳng ai sống được đến lúc xong.

Có cách nào tìm ra một ước mà không phải thử từng ước không?

![Hình 1. Ba người trước cánh cửa, mỗi người mang theo một thứ khác nhau.](figs/01-vi.svg)

## Alice lát gạch

Ba người tập trước với số $91$, vì ở đó nhìn được hết. Alice lát một hình vuông $10$ nhân $10$. Vậy là $100$ viên, thừa $9$. Cô bé nhấc ở góc ra một hình vuông $3$ nhân $3$. Bên cạnh còn thừa một dải rộng $3$ viên, cô cắt rời ra rồi ghép xuống dưới. Giờ trước mặt là một hình chữ nhật cao $7$ viên, dài $13$ viên.

![Hình 2. Hình vuông 100 viên gạch bớt đi hình vuông 9 viên thì thành hình chữ nhật 7 nhân 13.](figs/02-vi.svg)

Lúc nào cũng làm được như vậy. Nếu $n=x^2-y^2$ thì $n=(x-y)(x+y)$. Vậy ta tìm một số chính phương nhỉnh hơn $n$, sao cho phần thừa cũng là một số chính phương, tức là bình phương của một số nguyên. Đó là **phương pháp Fermat**, vẫn ông Fermat có câu hỏi mà bác gác cửa hay dùng.

Với cánh cửa, Alice phải bắt đầu từ $1422$, vì $1421^2$ vẫn còn nhỏ hơn.

| Bình phương của | Thừa ra | Có phải số chính phương không? |
|---:|---:|---|
| 1422 | 1057 | không, $32^2=1024$ và $33^2=1089$ |
| 1423 | 3902 | không, $62^2=3844$ và $63^2=3969$ |
| 1424 | 6749 | không, $82^2=6724$ và $83^2=6889$ |
| ... | ... | thêm 81 lần không |
| 1506 | 247 009 | phải, $497^2$ |

Đến hình vuông thứ $85$ thì cô tìm được. Vì sao lại đúng ở đó? $1506$ nằm chính giữa hai phần, và $497$ là khoảng cách từ điểm giữa tới mỗi phần. Hai phần gần nhau thì điểm giữa nằm sát trên căn của $n$, tìm một lát là thấy. Nếu một phần bé tí còn phần kia khổng lồ thì Alice lát gạch đến già cũng chưa xong.

## Giáo sư đoán số bước

Giáo sư Abel nhớ tới những chuyến đi với cái cốc. Ở bàn có $p$ chỗ với $p$ nguyên tố, ta xuất phát từ $1$ và cứ nhân với $2$ mãi. Sau $p-1$ bước, cốc đứng ở $1$, như Fermat nói, và sau số bước gấp đôi, gấp ba như thế thì cũng vậy.

Bây giờ $p$ nấp trong $n$, chưa ai nhìn thấy chiếc bàn của nó. Nhưng không cần nhìn thấy. Ta tính ở chiếc bàn lớn $n$ chỗ. Đem chỗ đứng ở đó chia cho $p$, số dư chính là chỗ đứng ở chiếc bàn ẩn. **Mỗi chuyến đi trên bàn lớn cũng là một chuyến đi trên bàn ẩn.** Giả sử ta đi $L$ bước, và may sao $L$ là bội của $p-1$. Khi đó ở bàn ẩn, cốc đứng ở $1$. Vậy $p$ chia hết $2^L-1$. Mà $p$ cũng chia hết $n$. Một số nằm trong cả hai thì ước chung lớn nhất sẽ lôi nó ra ánh sáng!

Với $91$, ông lấy $L=1\cdot2\cdot3=6$. $2^6-1=63$ và $\gcd(63,91)=7$. Phần $7$ bị bắt vì $7-1=6$. Phần $13$ thì không, vì $6$ không chia hết cho $12$. Thế là may, vì nếu cả hai cùng bị bắt thì ước chung lớn nhất là $91$, và ta chẳng biết thêm gì.

Chưa biết $p$ thì nên lấy $L$ bằng bao nhiêu? Lấy số nào là bội của càng nhiều số càng tốt: $1\cdot2\cdot3\cdot4\cdot5$ rồi cứ thế nhân tiếp. Hai chữ "có lẽ" trên tờ giấy là như vậy. Với cánh cửa, ông đi được đến đây:

$$L=1\cdot2\cdot3\cdot4\cdot5\cdot6\cdot7=5040,\qquad 2^{5040}\equiv6055,\qquad \gcd(6054;\,2\,021\,027)=1009$$

![Hình 3. Sau 5040 bước, ở bàn ẩn 1009 chỗ thì cốc đứng ở 1, còn ở bàn 2003 chỗ thì không.](figs/03-vi.svg)

Được việc là nhờ $1008=2\cdot2\cdot2\cdot2\cdot3\cdot3\cdot7$ chỉ gồm các số nguyên tố nhỏ và là ước của $5040$. Gặp phần kia thì đã thất vọng rồi: $2002=2\cdot7\cdot11\cdot13$, mà trong $5040$ không có $11$ với $13$. Đây là **phương pháp $p-1$ của Pollard**. Được hay hỏng là do các số nguyên tố trong $p-1$ có nhỏ hay không.

## Oliver đi vòng tròn

Quy tắc của Oliver rất đơn giản. Lấy một số, bình phương, cộng $1$, lúc nào cũng tính số dư modulo $n$. Từ $2$ ta được $5$, rồi $26$, rồi sau đó thì nhảy lung tung. Nhưng bàn ẩn chỉ có $p$ chỗ. Thế nào cũng có lúc chuyến đi quay lại một chỗ đã ghé, và từ đó nó chạy vòng tròn. Bàn lớn không cho thấy điều ấy, vì ở đó hai chỗ vẫn khác nhau. Nhưng hiệu của chúng là một bội của $p$. Lại gọi ước chung lớn nhất ra!

Làm sao nhận ra một vòng tròn mà mình không nhìn thấy? Ta cho hai người đi, vì thế mới cần hai đôi giày. Mỗi lượt, người chậm đi một bước, người nhanh đi hai bước. Khi cả hai đã ở trong vòng tròn, cứ mỗi lượt người nhanh rút ngắn được một chỗ, cho đến khi hai người đứng cùng một chỗ. Vậy sau mỗi lượt, ta hỏi ước chung lớn nhất của $n$ và hiệu giữa hai người.

Với $91$, sau lượt đầu người chậm đứng ở $5$, người nhanh ở $26$. Hiệu là $21$, và $\gcd(21,91)=7$. Xong, chỉ một lượt.

![Hình 4. Chuyến đi của Oliver trên bàn ẩn 2003 chỗ: 38 chỗ ở đoạn đường vào, rồi một vòng tròn 15 chỗ.](figs/04-vi.svg)

Bàn ẩn có $2003$ chỗ, ta dễ sợ rằng phải đi chừng $2003$ bước mới gặp lại chỗ cũ. Sớm hơn thế nhiều. Trong một lớp $23$ học sinh, khả năng có hai bạn trùng ngày sinh đã nhỉnh hơn một nửa, dù một năm có $365$ ngày. Với một chuyến đi nhảy ngẫu nhiên, thường chỉ cần số bước cỡ căn bậc hai của $p$, mà căn của $2003$ là gần $45$. Quy tắc của Oliver nhảy lung tung giống như ngẫu nhiên là điều người ta quan sát thấy, chưa ai chứng minh được cho thật chặt chẽ. Hình vẽ của chuyến đi có một cái đuôi và một vòng tròn, giống chữ Hy Lạp $\rho$, nên cách này gọi là **phương pháp rho của Pollard**.

Sau $45$ lượt, người chậm đứng ở $505\,057$, người nhanh ở $280\,721$. Hiệu là $224\,336=112\cdot2003$. Oliver thấy số $2003$, chạy ngay lên trước cửa và hét to, to đến nỗi dưới xưởng khóa có một ngọn đèn bật sáng.

Cánh cửa im lặng. Rồi nó ho một tiếng. "Số nhỏ hơn cơ", nó nói, và tối ấy không nói thêm lời nào nữa.

::: {.verse}
**Mỗi tối một câu**

| Hai đôi giày chạy mòn chân,
|     Tìm ra được số, reo gần reo xa.
| Cửa ho một tiếng: "Không mà!
|     Số kia bé tí mới là số tôi."
| Thềm khuya ba bóng cùng ngồi,
|     Hai người biết trước, im rồi, không khoe.
:::

Bởi vì trên giấy của Alice và của giáo sư Abel đều có số $1009$ từ trước. Tối ấy thì có cũng chẳng để làm gì nữa.

## Cách nào cho số nào?

Ba người có cả đêm để so sánh.

| Cách | Nhanh khi | Kẹt khi | Với cánh cửa |
|---|---|---|---|
| Lát gạch (Fermat) | hai phần gần nhau | một phần lớn hơn phần kia nhiều | 85 hình vuông |
| Đoán số bước ($p-1$) | $p-1$ chỉ gồm số nguyên tố nhỏ | $p-1$ có một số nguyên tố lớn | $L$ nhân tới $7$ |
| Hai người đi (rho) | có một phần không quá lớn | cả hai phần đều khổng lồ | 45 lượt |

Cả ba cách đều không biết trước mình có nhanh hay không. Muốn biết thì phải biết hai phần rồi. Vì thế người ta thử tất cả, và theo mức kiên nhẫn tăng dần: vài hình vuông, vài lũy thừa, rồi đến hai người đi. Nếu chia thử, họ sẽ cần $169$ số nguyên tố cho tới $1009$. Với cánh cửa này thì vẫn làm được. Nhưng nếu phần nhỏ hơn có $20$ chữ số thì số nguyên tố phải thử nhiều không xuể, còn hai người đi cần cỡ mười tỉ lượt, và máy tính lo được.

Với những phần dài $100$ chữ số thì cả ba đều bó tay, trừ khi chúng có một trong những điểm yếu kia. Khi ấy người ta quay lại với những viên gạch của Alice, kèm một mẹo. Với $1649$, mấy hình vuông đầu đều không khớp. $41^2$ thừa $32$, còn $43^2$ thừa $200$. Cả hai đều không phải số chính phương, nhưng nhân với nhau thì được:

$$32\cdot200=6400=80^2$$

![Hình 5. Hai phần thừa không phải số chính phương, nhân lại thì thành số chính phương.](figs/05-vi.svg)

Vậy $(41\cdot43)^2$ và $80^2$ đứng cùng một chỗ, mà $41\cdot43$ dư $114$. Khi đó $1649$ chia hết $114^2-80^2=34\cdot194$, nhưng không chia hết thừa số nào. Nó chia mình ra hai bên, như số $561$ trên dải giấy, và $\gcd(34,1649)=17$. Những máy tính lớn nhất cũng làm đúng như thế: chúng gom hàng triệu phần thừa chỉ gồm các số nguyên tố nhỏ, rồi tìm trong đó một nhóm nhân lại thành số chính phương. Với những số lớn không có điểm yếu nào, đó là cách nhanh nhất ta đang có. Nhưng nó vẫn chậm.

## Con đường đã đi

![Hình 6. Ba lối tới một ước, và một ý tưởng cho những số lớn.](figs/06-vi.svg)

::: {.verse}
**Chiếc bàn ẩn**

| Bàn kia ẩn ở nơi nào,
|     Ta đi một bước, nó vào bước theo.
| Đến khi lối cũ quanh queo,
|     Đem hai chỗ ấy trừ vèo là ra.
| Ước chung lớn nhất gọi ta:
|     "Số này nấp kỹ, nay đà lộ thân."
:::

Tối hôm sau, Alice bước lên và nói: "Một nghìn không trăm linh chín." Cô nói bằng giọng bình thường. Có tiếng lách cách, rồi cánh cửa mở ra êm ru, như thể nó chỉ đợi một người lễ phép. Phía sau là một căn phòng nhỏ khô ráo, có một cái bàn, và trên bàn là một chiếc hộp sắt có khe bỏ thư. Trên nắp hộp cũng có một con số, nhưng số này dài $617$ chữ số và chạy ba vòng quanh mép.

Họ có gạch, có một chữ "có lẽ", có hai đôi giày. Họ làm tới sáng. Alice không gặp số chính phương nào, ước chung lớn nhất của giáo sư Abel cứ là $1$, còn hai người đi của Oliver quay về với đế giày thủng lỗ. Tất cả những gì đã mở được cánh cửa đều trượt khỏi chiếc hộp. Con số ấy chỉ dài hơn thôi, hay đã có ai chọn nó thật cẩn thận?

## Bí mật toán học

> **Phương pháp Fermat:** nếu $n$ lẻ và $n=ab$ với $a\ge b$ thì $n=x^2-y^2$ với $x=\frac{a+b}2$ và $y=\frac{a-b}2$. Ta thử $x$ tăng dần từ $\sqrt n$ cho đến khi $x^2-n$ là số chính phương.
>
> **Phương pháp $p-1$ của Pollard:** cho $p$ là một ước nguyên tố của $n$ và $p$ không chia hết $a$. Nếu $p-1$ chia hết $L$ thì $p$ chia hết $\gcd(a^L-1,n)$.
>
> **Phương pháp rho của Pollard:** cho $x_0=2$ và $x_{i+1}\equiv x_i^2+c\pmod n$. Nếu $x_i\equiv x_{2i}\pmod p$ với một ước nguyên tố $p$ của $n$ thì $p$ chia hết $\gcd(x_i-x_{2i},n)$.
>
> **Hai số chính phương:** nếu $x^2\equiv y^2\pmod n$ và $x\not\equiv\pm y\pmod n$ thì $\gcd(x-y,n)$ là một ước của $n$ khác $1$ và khác $n$.

Cách đọc các ký hiệu: $L$ là số bước ta đoán. $x_i$ là chỗ của người chậm sau $i$ lượt, $x_{2i}$ là chỗ của người nhanh. $c$ là số cộng thêm sau khi bình phương, ở đây là $1$. Nếu ước chung lớn nhất trong cách thứ hai hoặc thứ ba lại bằng chính $n$ thì mọi phần đã bị bắt cùng một lúc. Khi đó ta làm lại với $a$ khác hoặc $c$ khác.

Vì sao cách thứ hai đúng? Theo Fermat, $a^{p-1}\equiv1\pmod p$. Nếu $L=(p-1)m$ thì $a^L=(a^{p-1})^m\equiv1^m=1\pmod p$. Vậy $p$ chia hết $a^L-1$, lại chia hết $n$, nên chia hết ước chung lớn nhất của chúng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp Fermat | Hình vuông gạch khuyết một hình vuông | Tìm hai phần nằm gần nhau |
| Bàn ẩn | Mỗi bước ở bàn lớn cũng là một bước ở bàn nhỏ | Tính với $p$ mà không cần biết $p$ |
| Phương pháp $p-1$ | Đoán số bước để cốc dừng ở $1$ | Tìm $p$ khi $p-1$ chỉ gồm số nguyên tố nhỏ |
| Phương pháp rho | Hai người đi vòng tròn | Tìm một phần không quá lớn |
| Hai số chính phương | $32$ và $200$ nhân lại thành $80^2$ | Phân tích những số lớn nhất, chậm rãi |

## Thử nghĩ xem

1. Hãy phân tích $8051$ bằng cách lát gạch. Bạn cần mấy hình vuông, và điều đó cho biết gì về hai phần?
2. $4087=61\cdot67$. Vì sao với $L=1\cdot2\cdot3\cdot4\cdot5=120$, phương pháp $p-1$ đã tìm được một phần, và đó là phần nào?
3. Trong phương pháp rho, nếu cả hai người mỗi lượt đều đi một bước thì chuyện gì xảy ra?

::: {.answers}
**Lời giải.** 1. Một: $90^2=8100$ thừa $49=7^2$. Vậy $8051=(90-7)(90+7)=83\cdot97$, và hai phần nằm gần nhau. 2. $60=2\cdot2\cdot3\cdot5$ là ước của $120$, nên ở bàn ẩn $61$ chỗ, cốc đứng ở $1$. Còn $66$ có thừa số nguyên tố $11$ nên không phải ước của $120$. Phần tìm được là $61$. 3. Hai người lúc nào cũng đứng cùng một chỗ, ở bàn lớn cũng vậy. Hiệu luôn là $0$, mà ước chung lớn nhất của $0$ và $n$ là $n$. Ta chẳng biết thêm gì về hai phần.
:::

## Ghi chú lịch sử

**Hai mươi mốt chữ số.** Năm 1903, Frank Nelson Cole công bố cách phân tích $2^{67}-1$. Đó là số $147\,573\,952\,589\,676\,412\,927$, và ông là người đầu tiên viết được nó thành tích: $193\,707\,721\cdot761\,838\,257\,287$. Ông dùng số dư của các bình phương, vậy cũng là bà con với Alice và những viên gạch. Chúng tôi đã cho hai người đi thử trên số của Cole, theo quy tắc của Oliver và từ cùng chỗ xuất phát. Họ tìm ra phần nhỏ hơn sau $5528$ lượt, máy tính làm chưa tới một giây. Lời giải chỉ dài một dòng, ai cũng nhân lại để kiểm được. Lâu là lâu ở chỗ đi tìm.

*Nguồn: MacTutor History of Mathematics, "Frank Nelson Cole". Số lượt do chương trình của chương này đếm.*
