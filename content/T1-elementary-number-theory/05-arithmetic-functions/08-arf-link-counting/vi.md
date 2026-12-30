---
title: Bớt quá tay thì trả lại
form: 2
quote: "Chúng tôi là âm mười hai tấm, và chúng tôi muốn được ngồi cạnh nhau."
by: "Một nhóm thẻ không hề có trong ngăn kéo"
---

Trong gói hàng gửi từ Thành phố Những Cây Cầu có một ngăn kéo, ba chiếc vòng gỗ và bốn trang xin lỗi. Trang thứ nhất, anh thư ký giải thích rằng mình chẳng làm gì sai. Trang thứ hai, anh giải thích rằng mình không cố ý. Đến trang thứ ba mới thấy chuyện gì đã xảy ra.

Ngăn kéo có 360 tấm thẻ, ghi các số từ 1 đến 360. Anh thư ký phải tìm xem có bao nhiêu số lạ với 360, tức là không có chung số nguyên tố nào với 360. Trong va li của 360 có các số nguyên tố 2, 3 và 5, nên anh làm cho mỗi số một chiếc vòng. Thẻ nào chia hết cho 2 thì vào vòng số 2, với số 3 và số 5 cũng vậy. Làm việc này chẳng cần nhìn đến thẻ. Cứ hai tấm có một tấm của số 2, ba tấm có một tấm của số 3, năm tấm có một tấm của số 5. Anh ghi: lấy ra 180, lấy ra 120, lấy ra 72. Rồi anh cộng lại, được 372. Anh đã lấy 372 tấm thẻ ra khỏi một ngăn kéo chỉ có 360 tấm, và đã ký tên bên dưới.

![Hình 1. Những gì anh thư ký đã ghi. Ba chồng thẻ nối lại dài hơn cả ngăn kéo.](figs/01-vi.svg)

"Vậy là anh ấy nợ ngăn kéo mười hai tấm," Oliver nói, rồi cậu xếp mười hai chỗ trống trên bàn, phòng khi các tấm ấy đến.

Alice kéo ngăn kéo ra. Bên trong không hề trống, và trông cũng không giống như đang có ai nợ nần gì. Cô đếm những tấm thẻ không bị vòng nào gọi, và được 96 tấm. Vậy là ba con số đúng cộng trừ với nhau thì ra $-12$, còn sự thật là 96. Ai đã lẳng lặng trả lại 108 tấm thẻ?

## Ngăn kéo ba mươi tấm

Cứ nhìn chằm chằm vào 360 tấm thẻ thì chẳng tìm ra chỗ sai. Alice lấy ba mươi tấm đầu. Thế là đủ, vì qua số 30 thì mọi chuyện lặp lại từ đầu. Thẻ 31 nằm trong cùng những vòng với thẻ 1, tức là không vòng nào, còn thẻ 36 thì giống thẻ 6. Ngăn kéo lớn chẳng qua là mười hai ngăn kéo nhỏ nối đuôi nhau.

Trong ngăn kéo nhỏ, số 2 gọi 15 tấm, số 3 gọi 10 tấm, số 5 gọi 6 tấm. Vậy là 31 trong 30 tấm, thừa một. Mười hai ngăn kéo nhỏ thì thừa mười hai, đúng bằng số khách mà Oliver đã dọn chỗ. Chỗ sai vẫn còn đó, và bây giờ đã đủ nhỏ để tóm được.

Cô đặt ba chiếc vòng xuống sàn cho gối lên nhau, rồi xếp từng tấm thẻ vào đúng chỗ.

![Hình 2. Các thẻ từ 1 đến 30 trong ba chiếc vòng. Thẻ 6 nằm trong hai vòng, còn thẻ 30 nằm trong cả ba.](figs/02-vi.svg)

Trên sàn chỉ có một tấm thẻ mang số 6. Nhưng anh thư ký đã ghi tấm ấy một lần cùng các bội của 2, rồi một lần nữa cùng các bội của 3. Anh không đếm thẻ. Anh đếm số lần gọi, mà có những tấm bị gọi hơn một lần.

Cách chữa thì ta đã biết từ hôm có chuỗi toàn hạt xanh: đã bớt hai lần thì trả lại một lần. Số 2 và số 3 cùng gọi các bội của 6, có 5 tấm. Số 2 và số 5 cùng gọi các bội của 10, có 3 tấm. Số 3 và số 5 cùng gọi 15 và 30, có 2 tấm. Vậy phải trả lại 10 tấm, và $30-31+10=9$.

Dừng ở đây thì đẹp quá, nhưng lại sai. Nằm ngoài các vòng là 1, 7, 11, 13, 17, 19, 23 và 29, cả thảy tám tấm. Giờ lại thừa ra một tấm. Đó là tấm nào?

## Hỏi từng tấm thẻ một

Muốn tìm ra thì đừng hỏi các chồng thẻ. Hãy cầm một tấm lên và xem mỗi lượt đã làm gì với tấm ấy. Lúc đầu thẻ nằm trong ngăn kéo và được tính là 1. Cứ một vòng có chứa thẻ thì thẻ bị bớt một lần. Cứ một cặp vòng cùng chứa thẻ thì thẻ được trả lại một lần.

| Thẻ | Nằm trong các vòng | Tổng đến lúc này | Còn lại |
|---:|:---:|:---:|---:|
| 7 | không vòng nào | $1$ | 1 |
| 4 | 2 | $1-1$ | 0 |
| 6 | 2, 3 | $1-2+1$ | 0 |
| 30 | 2, 3, 5 | $1-3+3$ | 1 |

Tấm thứ chín đây rồi. Thẻ 30 nằm trong ba vòng, mà từ ba vòng thì chọn được ba cặp: 2 với 3, 2 với 5, 3 với 5. Thẻ ấy ra đi ba lần, trở về ba lần, rồi lại nằm trong ngăn kéo như chưa hề có chuyện gì. Vậy phải thêm một lượt nữa. Những thẻ nằm trong cả ba vòng thì bớt đi lần nữa, và trong ngăn kéo nhỏ chỉ có mỗi tấm 30. Tổng của thẻ 30 bây giờ là $1-3+3-1=0$, còn của ngăn kéo là $30-31+10-1=8$.

![Hình 3. Tổng của bốn tấm thẻ sau mỗi lượt. Thẻ 30 xuống tận −2 rồi mới nằm yên ở 0.](figs/03-vi.svg)

::: {.verse}
**Lời than của thẻ Ba Mươi**

| Một mình mà gọi ba lần,
|     Đi ra ba lượt, đôi chân rã rời.
| Trả về cũng đủ ba nơi,
|     Quay vào ba bận, lại ngồi trong ngăn.
| Rồi ba vòng gỗ tần ngần
|     Cùng kêu một tiếng, tôi dần bước ra.
| Đếm đi đếm lại trong nhà,
|     Ra vào bảy lượt, vẫn là số không.
:::

Ngăn kéo lớn cũng đi đúng con đường ấy. Các cặp vòng gọi $60+36+24=120$ tấm, còn cả ba vòng cùng gọi thì cứ ba mươi tấm có một, tức là 12:

$$360-372+120-12=96$$

Ba con số của anh thư ký vốn đúng cả. Anh chỉ dừng tay quá sớm. Cách đếm này gọi là **nguyên lý bù trừ**: bớt đi, trả lại, rồi lại bớt đi, cho đến khi không còn cách nào chọn thêm vòng nữa.

## Vì sao lúc nào cũng khớp

Với ba vòng thì Oliver yên lòng. Nhưng bốn vòng thì sao, một trăm vòng thì sao? Một tấm thẻ nằm trong bốn vòng thì còn thử được. Từ bốn vòng, chọn một vòng có 4 cách, chọn hai có 6 cách, chọn ba có 4 cách, chọn cả bốn có một cách, và $1-4+6-4+1=0$. Nhưng với một trăm vòng thì thử không xuể. Phải có một lý do.

Hãy nhìn lại thẻ 30. Mỗi khi có người chọn vài vòng trong số các vòng chứa nó, thẻ lại bị gọi. Lúc đầu, khi chưa ai chọn vòng nào, thẻ cũng đã có mặt. Vậy trong tổng của thẻ này, mỗi cách chọn vòng góp một số hạng. Số vòng được chọn là chẵn thì số hạng là $+1$, là lẻ thì số hạng là $-1$. Bây giờ cứ để thẻ tự chọn một vòng yêu thích, chẳng hạn vòng số 2. Hàng trên, ta bày những cách chọn không có vòng yêu thích. Bên dưới mỗi cách, ta bày chính cách chọn ấy có thêm vòng yêu thích.

![Hình 4. Tám cách chọn vòng cho thẻ 30. Ở mỗi cặp, cách chọn bên dưới có thêm vòng số 2 nên mang dấu ngược lại.](figs/04-vi.svg)

Thêm một vòng thì chẵn hóa lẻ, lẻ hóa chẵn. Vì thế cặp nào cũng có một dấu cộng và một dấu trừ, cộng lại bằng 0, và không cách chọn nào lẻ đôi. Bạn thấy đấy, ta chỉ cần rất ít: một vòng có chứa tấm thẻ, để làm vòng yêu thích. Có một trăm vòng thì số cặp nhiều đến mức chẳng ai viết ra hết được, nhưng cặp nào cũng vẫn bằng 0.

Còn một tấm như thẻ 7, chẳng nằm trong vòng nào? Thẻ ấy không có vòng yêu thích. Với thẻ 7 chỉ có đúng một cách chọn, cách lúc đầu, mang dấu cộng, và không ai lấy dấu cộng ấy đi. Vậy thẻ nào nằm trong vòng thì được tính là 0, thẻ nào nằm ngoài thì được tính là 1, và cả tổng đúng bằng số thẻ nằm ngoài. Muốn thế thì phải đi cho hết các lượt. Dừng giữa chừng thì các cặp bị xé lẻ, và rồi lại có người nợ người khác mười hai tấm thẻ.

## Những con dấu cũ ở một chỗ mới

Bức hình với các cặp trông quen quen. Ở quầy thứ năm, ta đã bày các túi của 30 đúng như thế, một hàng không có khối 2, một hàng có. Không phải tình cờ. Một cách chọn vòng chính là một chiếc túi đựng những số nguyên tố ấy. Hãy nhân chúng với nhau và gọi tích là $d$. Một tấm thẻ nằm trong tất cả các vòng được chọn khi thẻ chia hết cho $d$, mà trong ngăn kéo thì cứ $d$ tấm có một tấm như vậy, nên có $360/d$ tấm. Còn dấu, cộng khi có chẵn số nguyên tố và trừ khi có lẻ, chính là con dấu $\mu(d)$.

| Số vòng được chọn | Tích $d$ | Con dấu $\mu(d)$ | Số thẻ $360/d$ |
|:---|:---:|:---:|---:|
| không vòng nào | 1 | cộng | 360 |
| một | 2, 3, 5 | trừ | 180, 120, 72 |
| hai | 6, 10, 15 | cộng | 60, 36, 24 |
| ba | 30 | trừ | 12 |

Vậy số các số lạ của $n$, mà quầy thứ ba vẫn đếm bằng đèn, là

$$\varphi(n)=\sum_{d\mid n}\mu(d)\cdot\frac nd$$

Công thức này đã có lần hiện ra từ quyển sổ các tổng. Lần này ta được xem nó làm việc trên từng tấm thẻ: các con dấu cho biết lượt nào bớt, lượt nào trả.

Nhưng 360 có 24 ước, mà trong bảng chỉ có tám. Ở trang thứ tư, anh thư ký hỏi, bằng nét chữ rất nhỏ, có phải mình đã quên một chiếc vòng cho số 4 hay không, vì trong va li có tận ba khối 2. Oliver tháo một chiếc đai ở thùng nước mưa và viết số 4 lên đó.

![Hình 5. Chiếc vòng số 4. Cả vòng nằm gọn trong vòng số 2, và không có tấm nào chỉ mình số 4 gọi.](figs/05-vi.svg)

Vòng này gọi 90 tấm. Nhưng cả 90 tấm đều đã nằm trong vòng số 2. Vòng số 4 bớt đi 90 tấm, thì vòng số 4 cùng vòng số 2 lại trả về đúng 90 tấm ấy. Ghép thêm các vòng khác cũng thế: một cách chọn có vòng 4 mà không có vòng 2 gọi đúng những tấm mà cách chọn có thêm vòng 2 cũng gọi, và mang dấu ngược lại. Vậy mọi cách chọn có vòng 4 đều khử nhau hết, và chiếc đai cứ ở yên trên thùng cũng được. Với chuyện này, quầy thứ năm đã có sẵn con dấu không nói gì. $\mu(4)=0$ không phải là do cô thư ký trái tính. Các bội của 4 đã có số 2 lo rồi.

## Ba chiếc thang

Có nhất thiết phải là các ước không? Năm 1964, nhà toán học Gian-Carlo Rota nhận ra rằng các vòng, các ước, và cả một chiếc thang bình thường, đều thuộc cùng một loại. Có những bậc, và một số bậc đứng dưới những bậc khác. Trên mỗi bậc, ta có thể ghi tổng của mọi thứ ở bậc ấy và ở các bậc bên dưới. Từ các tổng ấy, bao giờ cũng tìm lại được những số ban đầu, miễn là mỗi bậc có con dấu đúng. Tìm con dấu thì chỉ có một quy tắc: bậc thấp nhất nhận 1, còn mỗi bậc khác nhận con số làm cho các con dấu ở đó và bên dưới cộng lại bằng 0.

![Hình 6. Ba chiếc thang, một quy tắc cho các con dấu. Đường nối cho biết bậc thấp đứng dưới bậc cao.](figs/06-vi.svg)

Trên chiếc thang bình thường, bậc thứ hai phải nhận $-1$, vì $1-1=0$. Đến bậc thứ ba thì tổng bên dưới đã là 0 rồi, nên bậc này nhận 0, và các bậc sau cũng thế. Để làm gì vậy? Tối nào ông hàng trà cũng ghi tổng số chén trà đã uống từ ngày đầu tiên. Muốn biết riêng hôm nay uống bao nhiêu, ông lấy tổng của hôm nay với dấu cộng, tổng của hôm qua với dấu trừ, còn các tổng cũ hơn thì để yên. Các con dấu 1, $-1$, 0, 0 nói đúng điều đó.

Trên chiếc thang thứ hai là các cách chọn ba vòng, và cách chọn này đứng dưới cách chọn kia nếu là một phần của cách kia. Quy tắc cho ra cộng rồi trừ, cứ thế thay nhau. Trên chiếc thang thứ ba là các ước của 12, và số này đứng dưới số kia nếu là ước của số kia. Quy tắc cho ra đúng $\mu$, với số 0 ở 4 và ở 12. Quy tắc không bao giờ hỏi trên các bậc ghi gì. Vì thế ai đã hiểu trên một chiếc thang thì mang sang mọi chiếc thang khác được.

## Sáu vòng bốn hạt

Dưới đáy gói hàng còn một tờ đặt hàng của người bán hạt. Ông muốn có tất cả các vòng bốn hạt, xanh và cam, lần này kể cả vòng không thật. Có $2^4=16$ chuỗi, và một vòng cắt được ở bốn chỗ. Oliver chia và được bốn vòng. Alice xâu hạt và được sáu.

![Hình 7. Sáu vòng bốn hạt. Bên dưới là số chuỗi cắt ra được từ vòng, nhân với số phép xoay giữ nguyên mỗi chuỗi.](figs/07-vi.svg)

Chia cho 4 chỉ đúng khi vòng nào cũng cho bốn chuỗi khác nhau. Vòng toàn hạt xanh chỉ cho một. Với các tấm thẻ thì có tấm bị tính quá nhiều, còn ở đây có vòng bị tính quá ít. Lối thoát là đếm một thứ khác, thứ mà vòng nào cũng có nhiều như nhau.

Hãy lấy một chuỗi và xoay đi 0, 1, 2 hoặc 3 hạt. Hạt nào rơi ra ở đầu thì quay lại ở cuối. Trong bốn phép xoay ấy, bao nhiêu phép giữ chuỗi y nguyên? Với chuỗi toàn hạt xanh thì cả bốn. Chuỗi xanh, cam, xanh, cam có hai phép, xoay 0 hạt và xoay 2 hạt. Chuỗi của một vòng thật chỉ có một, là xoay 0 hạt. Vậy vòng nào càng ít chuỗi thì mỗi chuỗi càng có nhiều phép xoay, và tích lúc nào cũng là 4: $1\cdot4$, $2\cdot2$, $4\cdot1$. Nếu mẫu lặp lại sau $d$ hạt thì có $d$ chuỗi, và mỗi chuỗi được $4/d$ phép xoay để yên.

Bây giờ hãy đếm các phép xoay ấy từ phía bên kia. Đừng hỏi từng chuỗi xem có bao nhiêu phép xoay. Hãy hỏi từng phép xoay xem giữ nguyên bao nhiêu chuỗi.

| Xoay đi | Những hạt phải cùng màu | Số chuỗi giữ nguyên |
|---:|:---|---:|
| 0 | không cần | 16 |
| 1 | cả bốn hạt | 2 |
| 2 | hai hạt đối diện nhau | 4 |
| 3 | cả bốn hạt | 2 |

Cộng lại được 24. Trong đó vòng nào cũng có mặt bốn lần, vậy có $24:4=6$ vòng. Số vòng chính là trung bình của số chuỗi mà các phép xoay giữ nguyên. Hai phép xoay 1 hạt và 3 hạt cho kết quả như nhau, vì 1 và 3 là hai số lạ của 4: cứ bước đều như thế thì phép nào cũng đi qua đủ mọi chỗ. Thế là quầy thứ ba cũng góp một tay vào việc buôn hạt.

## Con đường đã đi

![Hình 8. Từ âm mười hai tấm thẻ đến sáu chiếc vòng.](figs/08-vi.svg)

Bà trưởng phòng tự tay viết thư trả lời: các con số của anh thư ký đều đúng, anh chỉ việc làm tiếp, một lượt cộng rồi một lượt trừ. Thư gửi sang thành phố khác thì phải có con dấu lớn. Con dấu ấy treo bằng một sợi dây dưới trần sảnh, to bằng ổ bánh mì, và chỉ hạ xuống khi phép tính khớp. Mọi người ngẩng lên. Trong ngăn kéo có 96 tấm, trong thư cũng ghi 96. Sợi dây kêu kẽo kẹt, rồi con dấu giáng xuống tờ giấy đánh thịch một tiếng. Đã nhiều năm nay trong tòa nhà này chưa có tiếng động nào to đến thế, và bà trưởng phòng đặt ngón tay lên môi, nghiêm khắc nhìn con dấu. Trên giấy hiện ra một sàn nhà lát gạch, một hình vuông nhỏ nằm cạnh một hình vuông lớn hơn. Chẳng ai biết hình ấy thì dính dáng gì đến ước số. Oliver mang gói hàng ra bưu điện, và khi cậu quay lại thì trời đã tối, cửa đã khóa. Nhưng sau cửa sổ của sảnh, một ngọn đèn đang chậm rãi đi từ quầy này sang quầy khác. Ai lại làm việc ở phòng hồ sơ ước số vào ban đêm?

## Bí mật toán học

> **Nguyên lý bù trừ.** Cho $A_1,\dots,A_r$ là các tập con của một tập hữu hạn $X$. Với mỗi cách chọn $S\subseteq\{1,\dots,r\}$, gọi $N(S)$ là số phần tử nằm trong mọi $A_i$ với $i\in S$, và $N(\emptyset)=|X|$. Số phần tử không nằm trong $A_i$ nào là
>
> $$\sum_{S}(-1)^{|S|}\,N(S).$$
>
> **Các số nguyên tố cùng nhau với $n$.** Với $n\ge1$,
>
> $$\varphi(n)=\sum_{d\mid n}\mu(d)\,\frac nd=n\prod_{p\mid n}\left(1-\frac1p\right).$$
>
> **Con dấu cho mọi thứ tự.** Trong một tập hữu hạn được sắp thứ tự, có phần tử nhỏ nhất $0$, đặt $\mu(0)=1$ và $\sum_{y\le x}\mu(y)=0$ với mỗi $x\ne0$. Với các ước của $n$, xếp theo quan hệ chia hết, ta được đúng hàm $\mu$ cũ.
>
> **Mọi chiếc vòng.** Với $a$ màu, có
>
> $$\frac1n\sum_{d\mid n}\varphi(d)\,a^{n/d}$$
>
> vòng gồm $n$ hạt. Hai vòng chỉ khác nhau một phép xoay thì tính là một.

Cách đọc: $S\subseteq\{1,\dots,r\}$ là một cách chọn vòng, $|S|$ là số vòng được chọn, còn $\emptyset$ là cách không chọn vòng nào. $(-1)^{|S|}$ bằng $1$ khi số vòng là chẵn và bằng $-1$ khi số vòng là lẻ. $\prod_{p\mid n}$ nghĩa là nhân theo mọi số nguyên tố trong va li của $n$, mỗi số một lần. Với 360, đó là $360\cdot\frac12\cdot\frac23\cdot\frac45=96$. Trong công thức cuối, $\varphi(d)$ là số phép xoay giữ nguyên đúng $a^{n/d}$ chuỗi. Với $n=4$ và $a=2$, công thức cho $(16+4+2\cdot2):4=6$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nguyên lý bù trừ | 372 tấm thẻ trong 360 tấm | Đếm những gì không nằm trong vòng nào |
| Vì sao luôn khớp | Thẻ 30 và vòng yêu thích | Tin dùng được với bao nhiêu vòng cũng được |
| $\mu$ viết các dấu | Tích của các vòng được chọn | Đọc $\varphi(n)$ từ các số nguyên tố |
| $\mu(4)=0$ | Chiếc đai thùng nước mưa | Bỏ qua thứ không làm thay đổi gì |
| Con dấu cho mọi thứ tự | Ba chiếc thang | Gỡ các tổng, dù trên các bậc ghi gì |
| Số vòng là một trung bình | Một chuỗi có bốn phép xoay, bốn chuỗi có một phép | Đếm những thứ xoay đi vẫn như cũ |

## Thử nghĩ xem

1. Trong ngăn kéo có các thẻ từ 1 đến 100. Gọi bằng ba vòng 2, 3 và 7 thì còn lại bao nhiêu tấm? Lần này không phải phép chia nào cũng hết. Khi ấy phải làm sao?
2. Một phòng có 30 thư ký, 18 người uống trà, 12 người uống cà phê, trong đó 5 người uống cả hai. Bao nhiêu người không uống thứ nào?
3. Có bao nhiêu vòng ba hạt với ba màu?

::: {.answers}
**Lời giải.** 1. Làm tròn xuống, vì vòng chỉ gọi được cả tấm thẻ. Một vòng: $50+33+14=97$. Hai vòng: $16+7+4=27$. Ba vòng: các bội của 42, có 2. Còn lại $100-97+27-2=28$ tấm. 2. $30-18-12+5=5$ người. Quên trả lại thì ta sẽ tưởng ai cũng uống ít nhất một thứ. 3. Xoay 0 hạt giữ nguyên cả $3^3=27$ chuỗi, còn xoay 1 hạt hoặc 2 hạt chỉ giữ nguyên 3 chuỗi một màu. Vậy có $(27+3+3):3=11$ vòng.
:::

## Ghi chú lịch sử

**Người lính biển đúng quá sớm.** Daniel Augusto da Silva là sĩ quan hải quân Bồ Đào Nha và dạy ở trường hải quân tại Lisboa. Năm 1854, công trình về lý thuyết số của ông được in ở đó. Trong công trình ấy có quy tắc bớt đi rồi trả lại, và nhờ quy tắc này, có cả công thức của $\varphi(n)$. Nhưng công trình viết bằng tiếng Bồ Đào Nha, nên ở nước ngoài hầu như không ai đọc. Vào năm cuối đời ông, một phát hiện khác của ông được công bố ở Pháp như một điều mới, và trong một lá thư ông than rằng viết bằng tiếng Bồ Đào Nha thì có đáng gì. Phải nửa thế kỷ sau ngày in, nhà toán học Ý Cristoforo Alasia mới gần như tình cờ gặp công trình ấy và viết về nó. Vậy là ở đây cũng có thứ được trả lại, chỉ có điều trả muộn.

*Nguồn: Carlos Florentino, "Daniel Augusto da Silva, Poet of Mathematics", arXiv:1812.06267.*

**Một túi mẹo vặt.** Gian-Carlo Rota sinh năm 1932 ở Ý. Cha ông xây những ngôi nhà chịu được động đất, và là người chống Mussolini, nên bị Mussolini ghi tên vào danh sách phải giết. Năm 1945 cả gia đình phải chạy trốn, vượt biên giới sang Thụy Sĩ, về sau sang Ecuador. Năm 1964, khi đã ở Mỹ, Rota công bố một bài báo về hàm Möbius của mọi thứ tự. Một đồng nghiệp viết rằng trước đó, hầu như ai cũng coi nghệ thuật đếm "giỏi lắm cũng chỉ là một túi mẹo khéo rời rạc". Rota cho thấy trong túi ấy có những mẹo thật ra chỉ là một. Đó là mẹo của ba chiếc thang.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "Gian-Carlo Rota".*
