---
title: Đo từ trong, đo từ ngoài
form: 2
quote: "Cái gì đứng yên và có góc thì tôi đo được hết."
by: "Bà Rood, người đo đất, lưng quay về phía sông"
---

Cánh đồng rao bán theo mét vuông, mà không ai nói được nó có bao nhiêu mét vuông. Ba cạnh thì chẳng có gì phải bàn. Mặt trước là con đường, thẳng băng, dài $100$ mét. Ở cổng có một hàng rào vuông góc với đường, dài $20$ mét. Ở đầu kia có một hàng rào nữa, dài $120$ mét. Cạnh thứ tư là sông Dài, và xưa nay chưa ai dặn con sông phải chảy cho thẳng. Một cánh đồng rộng bao nhiêu, nếu có một cạnh bị cong?

Giáo sư Abel muốn mua cánh đồng để có chỗ ngồi nghĩ ngoài trời. Ông rủ hai người bạn nhỏ là cô bé Alice và cậu bé Oliver đi cùng để đo giúp. Giá là $3$ đồng vàng cho $100$ mét vuông. Người đứng ra bán thay cho Sở Đường Bộ là bà Rood, người đo đất. Bà mở chiếc bàn gấp, trải ra một tờ giấy có hai cột "Rộng bao nhiêu" và "Giá tiền". Rồi bà nhìn con sông một lúc lâu và đậy nắp bút lại.

## Những thứ đo được

Một mét vuông là một viên gạch vuông có cạnh một mét. Hình chữ nhật dài $100$ mét, sâu $20$ mét thì lát hết $2000$ viên như thế. Hình nào chỉ có cạnh thẳng cũng cắt được thành các tam giác, mà tam giác là một nửa hình chữ nhật. Nhưng chẳng tam giác nào có cạnh cong, nên dọc bờ sông lúc nào cũng còn sót lại vài mẩu vụn.

Dù sao bà Rood vẫn đo được **chiều sâu** của cánh đồng, tức là quãng từ đường ra tới sông, đo vuông góc với đường. Cứ hết một phần tư con đường bà lại căng một sợi dây, còn Oliver đọc số mét.

| Số mét tính từ cổng | 0 | 25 | 50 | 75 | 100 |
|---|---:|---:|---:|---:|---:|
| Chiều sâu, mét | 20 | 26,25 | 45 | 76,25 | 120 |

![Hình 1. Cánh đồng, phía dưới là đường, phía trên là sông. Ở cổng cánh đồng sâu 20 mét, ở đầu kia 120 mét, và từ đầu này sang đầu kia nó chỉ có sâu thêm.](figs/01-vi.svg)

## Ván và vải

Alice đo cho người mua. Cô chia cánh đồng thành bốn dải, dải nào cũng rộng $25$ mét, rồi đặt vào mỗi dải một tấm ván. Ván hình chữ nhật, nên cô biết ngay diện tích. Tấm ván bắt đầu từ đường và vươn ra phía sông xa hết mức, miễn là không thò ra mặt nước. Giáo sư sẵn lòng trả tiền cho ván, vì dưới ván chắc chắn là đất.

Bà Rood đo cho người bán, và bà lấy vải trải giường. Bà cũng dùng bốn dải ấy. Nhưng tấm vải nào của bà cũng trải tới tận ngọn cỏ xa nhất trong dải, thành ra một góc vải thõng xuống sông. Dưới vải là toàn bộ cánh đồng, cộng thêm một ít nước.

![Hình 2. Cùng bốn dải đất, đo hai lần. Tấm ván sâu bằng dải đất ở cọc bên trái, tấm vải sâu bằng dải đất ở cọc bên phải.](figs/02-vi.svg)

Ở dải thứ nhất, ván sâu $20$ mét, vải sâu $26{,}25$ mét. Ở dải cuối cùng, ván sâu $76{,}25$ mét, vải sâu $120$ mét. Tất cả các tấm ván che được

$$25\cdot(20+26{,}25+45+76{,}25)=4187{,}5$$

mét vuông, còn các tấm vải che

$$25\cdot(26{,}25+45+76{,}25+120)=6687{,}5.$$

Cứ $3$ đồng vàng một trăm mét vuông mà tính, Alice trả khoảng $126$ đồng, bà Rood đòi khoảng $201$ đồng. Vậy ai sai?

Không ai sai cả. Hai người chỉ dùng ba điều ai cũng công nhận về chuyện rộng hẹp. Hình chữ nhật thì lấy dài nhân rộng. Mảnh nằm trong thì không thể rộng hơn mảnh nằm ngoài. Cắt một hình thành nhiều mảnh thì diện tích các mảnh cộng lại bằng diện tích cả hình. Độ rộng của một mảnh đất phẳng gọi là **diện tích** của nó, và diện tích cánh đồng này ta viết là $A$. Ván nằm trong cánh đồng, cánh đồng nằm trong vải. Vậy

$$4187{,}5\le A\le6687{,}5,$$

mà chẳng ai phải đo thứ gì cong. Còn chuyện một cánh đồng cong quả thật có con số $A$ như thế thì cả hai đều tin sẵn, không hỏi lại.

## Con số ở giữa

Oliver giải quyết vụ này bằng cách lấy số ở giữa. Chính giữa hai số kia là $5437{,}5$. Thế là công bằng cho cả hai bên, và cậu viết luôn vào tờ giấy, ở cột "Rộng bao nhiêu".

Sau đó người ta cưa ván, cắt vải, và bây giờ có mười dải, mỗi dải rộng $10$ mét. Ván cộng lại được $4850$, vải cộng lại được $5850$. Số ở giữa là $5350$. Cánh đồng có nhúc nhích đâu, mà số ở giữa đã chạy đi chỗ khác. Đến khi chia thành một trăm dải thì số ấy lại chạy nữa.

| Số dải | Ván | Vải | Số ở giữa | Vải trừ ván |
|---:|---:|---:|---:|---:|
| 4 | 4187,5 | 6687,5 | 5437,5 | 2500 |
| 10 | 4850 | 5850 | 5350 | 1000 |
| 100 | 5283,5 | 5383,5 | 5333,5 | 100 |
| 1000 | 5328,335 | 5338,335 | 5333,335 | 10 |

![Hình 3. Ở mỗi hàng, diện tích nằm đâu đó trên thanh xám giữa ván và vải. Dấu chéo là số ở giữa, sang hàng khác thì nó lại dời chỗ.](figs/03-vi.svg)

Vậy số ở giữa chỉ là đoán mò, mà giữa ván và vải thì còn khối số khác đoán cũng hay chẳng kém. Trong bảng, thứ tin được là hai đầu của mỗi thanh.

::: {.verse}
**Số ở giữa của Oliver**

| Ván rằng ít, vải rằng nhiều,
| Oliver tính chia đều là hay.
| Lấy con số giữa chép ngay,
| ai qua cổng cũng thấy bày ở trên.
|
| Ván cưa, vải cắt hẹp thêm,
| sông không nhích lại, cỏ mềm vẫn nguyên.
| Chỉ riêng số giữa chẳng yên,
| mới ghi ở cổng đã liền chạy đi.
:::

## Phần còn ngờ bé lại được

Cột cuối của bảng cho biết ta còn phải ngờ bao nhiêu mét vuông. Nhìn lại hình 2 thì thấy vì sao phần ấy cứ bé dần. Tấm vải ở dải thứ nhất sâu đúng bằng tấm ván ở dải thứ hai. Tấm vải ở dải thứ hai sâu bằng tấm ván ở dải thứ ba, và cứ như thế. Cho nên khi lấy vải trừ ván, mọi thứ khử nhau hết, chỉ còn tấm vải cuối cùng và tấm ván đầu tiên. Hai tấm này chênh nhau $120-20=100$ mét, và cả hai đều rộng bằng một dải.

![Hình 4. Tấm vải nào cũng sâu bằng tấm ván kế tiếp. Chỉ có tấm vải cuối cùng và tấm ván đầu tiên là không có cặp.](figs/04-vi.svg)

Chia đều thành $n$ dải thì mỗi dải rộng $\frac{100}n$ mét. Vậy phần còn ngờ là $100\cdot\frac{100}n=\frac{10\,000}n$ mét vuông. Có hơn $10\,000$ dải thì chưa tới một mét vuông. Bạn đòi bé đến đâu cũng được.

Từ đó suy ra một điều, và Oliver thích điều này hơn cả số ở giữa của cậu. Giả sử có hai số khác nhau cùng nhận mình là diện tích. Hai số ấy phải cách nhau một quãng, chẳng hạn nửa mét vuông. Nhưng khi có $20\,001$ dải thì phần còn ngờ bé hơn nửa mét vuông, giữa ván và vải không đủ chỗ cho cả hai. Một trong hai số bị đẩy ra ngoài. Cặp số nào cũng gặp cảnh ấy, dù sát nhau đến mấy. **Nằm giữa mọi lần đặt ván và mọi lần trải vải, có nhiều nhất là một số.**

## Đó là số nào

Nhưng có số nào như thế không, và nếu có thì là số nào? Trước hết Alice bỏ riêng phần dễ ra. Dọc suốt con đường có một dải thẳng sâu $20$ mét, có diện tích $2000$ mét vuông. Còn lại là một góc cong, ở cổng sâu $0$ mét, ở đầu kia sâu $100$ mét. Góc này nằm trong một hình vuông cạnh $100$ mét, và ở chỗ cách cổng $x$ mét thì sâu $\frac{x^2}{100}$ mét. Bà Rood đem công thức ấy thử với những sợi dây khác thì đều khớp. Chẳng hạn ở mét thứ $50$ được $25$, cộng với dải thẳng là $45$. Bà cho rằng ở quãng giữa các sợi dây, con sông cũng theo đúng công thức này.

![Hình 5. Cánh đồng gồm một dải thẳng và một góc cong. Góc cong nằm trong một hình vuông cạnh 100 mét. Nó chiếm mấy phần hình vuông ấy?](figs/05-vi.svg)

Ta lại chia hình vuông thành bốn dải. Tại năm cái cọc, góc cong sâu $0$, $6{,}25$, $25$, $56{,}25$ và $100$ mét. Bây giờ cắt mỗi dải của hình vuông thành $16$ lát bằng nhau, lát này chồng trên lát kia. Mỗi lát sâu $100:16=6{,}25$ mét. Vậy tại các cọc, góc cong sâu $0,1,4,9$ và $16$ lát, toàn là số chính phương. Ván cộng lại được $0+1+4+9=14$ lát, vải được $1+4+9+16=30$ lát, còn cả hình vuông có $4\cdot16=64$ lát. Muốn cộng các số chính phương thì có một mẹo, và mẹo ấy dùng đến hình lập phương.

Lấy một khối lập phương ghép bằng những viên gỗ nhỏ, mỗi chiều hai viên. Phải đắp thêm bao nhiêu để mỗi chiều thành ba viên? Phải bọc thêm một lớp vỏ ở ba mặt. Ba tấm $2\cdot2$ viên thì nằm lọt trong lớp vỏ ấy, nhưng dọc các cạnh còn thiếu mấy viên. Ba tấm $3\cdot3$ viên thì lại thừa, vì ở các cạnh chúng chồng lên nhau. Vậy lớp vỏ có nhiều hơn $3\cdot4$ viên và ít hơn $3\cdot9$ viên. Đếm ra thì được $27-8=19$ viên.

![Hình 6. Khối lập phương lớn từ hai viên lên ba viên mỗi chiều. Lớp vỏ có 19 viên, nhiều hơn ba tấm 4 viên (bên trái) và ít hơn ba tấm 9 viên (bên phải).](figs/06-vi.svg)

Bây giờ đặt dải thứ ba bên cạnh lớp vỏ này. Tấm ván của dải ấy có $4=2\cdot2$ lát, tấm vải có $9=3\cdot3$ lát. Vậy ba lần tấm ván thì ít hơn lớp vỏ, ba lần tấm vải thì nhiều hơn. Dải nào cũng có lớp vỏ của mình như thế: dải thứ nhất ứng với viên gỗ đầu tiên, dải thứ tư ứng với lớp vỏ đưa khối gỗ từ ba viên lên bốn viên.

| Dải | Ba lần tấm ván | Lớp vỏ | Ba lần tấm vải |
|---:|---:|---:|---:|
| 1 | 0 | 1 | 3 |
| 2 | 3 | 7 | 12 |
| 3 | 12 | 19 | 27 |
| 4 | 27 | 37 | 48 |
| cộng | 42 | 64 | 90 |

Các lớp vỏ bọc lần lượt lên nhau thì thành cả khối lập phương, có $4\cdot4\cdot4=64$ viên. Số ấy lại đúng bằng số lát của hình vuông. Vậy ván chiếm chưa tới một phần ba hình vuông, còn vải chiếm hơn một phần ba. Với $n$ dải thì ta cắt mỗi dải thành $n^2$ lát. Khi ấy tại các cọc, góc cong lại sâu $0,1,4,9$ lát, cứ thế cho đến $n^2$. Hình vuông có $n\cdot n^2$ lát, khối lập phương có $n^3$ viên, và hai số ấy bằng nhau. Thế là với số dải nào, một phần ba cũng nằm giữa ván và vải, mà chỗ ấy chỉ đủ cho một số. Góc cong chiếm đúng một phần ba hình vuông.

$$A=2000+\frac{10\,000}3=5333\tfrac13.$$

Bà Rood mở nắp bút. Cứ $3$ đồng vàng một trăm mét vuông thì cánh đồng giá $160$ đồng vàng.

## Còn dùng được ở đâu

Nếu sông lại gần rồi lại ra xa thì tấm ván phải dừng ở chỗ nông nhất của dải, tấm vải phải vươn tới chỗ sâu nhất, và hai chỗ ấy có thể nằm bất cứ đâu trong dải. Các dải cũng không cần rộng bằng nhau.

![Hình 7. Con sông ra xa rồi quay lại, các dải rộng hẹp khác nhau. Tấm ván dừng ở chỗ nông nhất của dải, tấm vải vươn tới chỗ sâu nhất.](figs/07-vi.svg)

Cũng không nhất thiết phải là cánh đồng. Một đoàn tàu rời ga, mỗi lúc một nhanh, và cứ mười giây có người ghi tốc độ một lần. Trong mỗi mười giây, tàu đi được ít nhất là bằng quãng đường tính theo tốc độ lúc đầu, và nhiều nhất là bằng quãng đường tính theo tốc độ lúc cuối. Bây giờ con đường là thời gian, chiều sâu là tốc độ, còn diện tích là quãng đường tàu đã chạy.

## Con đường đã đi

![Hình 8. Hai cách đo đều đúng, và việc mà hai cách cùng nhau làm được.](figs/08-vi.svg)

::: {.verse}
**Điều ta biết**

| Ván nằm gọn trong đồng,
| đồng không hẹp hơn đó.
| Vải trùm ra tới sông,
| phủ hết từng ngọn cỏ.
|
| Dải càng cắt càng hẹp,
| phần ngờ càng bé dần.
| Hai số cùng chen đứng
| thì một số hụt chân.
|
| Không cưa theo mép nước,
| ván vẫn thẳng, không cong.
| Khối gỗ kia cho biết
| số nào là của đồng.
:::

Giáo sư đã rút ví ra thì một người của Sở Đường Bộ đi ngang. Thấy hàng cọc chưa được ngay ngắn, ông ấy nhổ lên rồi cắm lại vào những chỗ khác, theo ý ông ấy là gọn hơn. Bây giờ có dải rộng, có dải hẹp, ván của Alice đặt theo một hàng cọc, vải của bà Rood lại trải theo hàng cọc khác. Liệu có khi nào ván cộng lại còn nhiều hơn vải không?

## Bí mật toán học

> **Diện tích dưới đồ thị.** Cho hàm số $f$ trên $[a;b]$ với $f(x)\ge0$, và gọi $A$ là diện tích phần nằm giữa đồ thị và trục $x$. Chia $[a;b]$ thành nhiều đoạn. Trên mỗi đoạn lấy một hình chữ nhật nằm dưới đồ thị và một hình chữ nhật trùm lên đồ thị. Nếu diện tích có ba tính chất dưới đây thì
>
> $$\text{tổng các hình trong}\le A\le\text{tổng các hình ngoài}.$$
>
> **Ba tính chất của diện tích.** Hình chữ nhật rộng $w$, cao $h$ có diện tích $wh$. Hình nằm trong một hình khác thì diện tích không lớn hơn hình kia. Nếu cắt một hình thành nhiều mảnh thì diện tích của hình bằng tổng diện tích các mảnh.
>
> **Ví dụ.** Với $f(x)=x^2$ trên $[0;1]$ và $n$ đoạn bằng nhau, tổng trong $L_n$ và tổng ngoài $U_n$ là
>
> $$\begin{gathered}L_n=\frac{0^2+1^2+\cdots+(n-1)^2}{n^3},\qquad U_n=\frac{1^2+2^2+\cdots+n^2}{n^3},\\ U_n-L_n=\frac1n.\end{gathered}$$
>
> Với mọi $n$ ta có $L_n\le\frac13\le U_n$, và $\frac13$ là số duy nhất có tính chất này. Vậy diện tích bằng $\frac13$.

Cách đọc các ký hiệu: $[a;b]$ là đoạn thẳng từ $a$ đến $b$, kể cả hai đầu. Hàm số $f$ cho mỗi chỗ $x$ một số $f(x)$. Đồ thị là đường gồm mọi điểm nằm cao $f(x)$ ở phía trên chỗ $x$. Trong truyện, trục là con đường, đồ thị là bờ sông. Dấu $\cdots$ có nghĩa là cứ thế cộng tiếp. $L_n$ và $U_n$ lấy từ hai chữ tiếng Anh "lower" (dưới) và "upper" (trên), còn chữ $n$ nhỏ là số đoạn.

Vì sao chỉ có một số? Nếu $|A-\frac13|$ dương thì có một số $n$ mà $\frac1n<|A-\frac13|$. Nhưng $A$ và $\frac13$ đều nằm giữa $L_n$ và $U_n$, nên khoảng cách giữa chúng không quá $\frac1n$. Góc cong của cánh đồng chính là ví dụ này, phóng to $100$ lần cả bề ngang lẫn bề cao.

Lý lẽ trên còn một chỗ hổng. Ta mới chỉ ra rằng: *nếu* cánh đồng có diện tích với ba tính chất ấy thì diện tích là $5333\frac13$. Còn chuyện hình cong nào cũng có diện tích thì ta cứ thế mà tin. Toán học đi theo chiều ngược lại. Người ta *định nghĩa* diện tích dưới đồ thị là số duy nhất nằm giữa mọi tổng trong và mọi tổng ngoài, khi quả thật chỉ có một số như thế. Và nếu có chỗ $f(x)<0$ thì những hình chữ nhật nằm dưới trục được tính với dấu trừ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hình chữ nhật trong | Tấm ván không chạm nước | Có một số chắc chắn không quá lớn |
| Hình chữ nhật ngoài | Tấm vải trùm hết cỏ | Có một số chắc chắn không quá bé |
| Phần còn ngờ | Tấm vải cuối và tấm ván đầu | Biết phép đo tốt đến đâu |
| Một số duy nhất ở giữa | Hai số mà chỉ có chỗ cho một | Nói được diện tích của hình cong là gì |
| Diện tích dưới đường tốc độ | Đoàn tàu trên con đường thời gian | Từ tốc độ tính ra quãng đường |

## Thử nghĩ xem

1. Trong bốn dải của mình, Alice cắm thêm một cọc vào chính giữa dải thứ ba. Ván của cô có thể che được ít hơn trước không?
2. Với $1000$ dải, số ở giữa là $5333{,}335$. Số này cách diện tích đúng bao xa? Chỉ nhìn bảng thôi thì có biết được diện tích đúng không?
3. Có một con sông khác, ở cổng cách đường $20$ mét, ở đầu kia cách đường $5$ mét, và cứ thế gần lại dần. Bây giờ lấy vải trừ ván thì còn lại tấm vải nào và tấm ván nào?

::: {.answers}
**Lời giải.** 1. Không. Ở nửa trái của dải, tấm ván vẫn như cũ. Ở nửa phải, chỗ nào cũng sâu ít nhất bằng trước, nên tấm ván ở đó có thể dài hơn. 2. Số ở giữa lớn hơn diện tích đúng, và chỉ hơn $\frac1{600}$ mét vuông. Chỉ nhìn bảng thì ta mới biết diện tích ít nhất là $5328{,}335$ và nhiều nhất là $5338{,}335$. Muốn biết đó là $5333\frac13$ thì cần một lý do đúng với mọi số dải, và đó là mẹo với hình lập phương. 3. Bây giờ tấm vải sâu bằng dải đất ở cọc bên trái, tấm ván sâu bằng dải đất ở cọc bên phải. Tấm vải đầu tiên và tấm ván cuối cùng không có cặp. Phần còn ngờ là $15$ mét nhân với bề rộng một dải.
:::

## Ghi chú lịch sử

**Lấp tam giác vào hình cong.** Khoảng năm 225 trước Công nguyên, Archimedes đo phần mà một đường thẳng cắt ra từ một parabol. Mép góc cong của cánh đồng trong truyện cũng là một cung parabol. Ông đặt một tam giác vào phần ấy, rồi đặt những tam giác nhỏ hơn vào các khe còn hở, cứ thế mãi không dứt. Ông chứng tỏ được rằng phần ấy có diện tích bằng $\frac43$ diện tích tam giác có cùng đáy và cùng đỉnh. Cách lấp dần một hình từ bên trong của người Hy Lạp có tên là phương pháp vét cạn, vì các mảnh thẳng dần dần chiếm hết diện tích. Khoảng năm 370 trước Công nguyên, Eudoxus đã đặt cho phương pháp này một nền tảng khoa học.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The rise of calculus", MacTutor History of Mathematics Archive.*
