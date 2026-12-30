---
title: Bước nhỏ, sông rộng
form: 2
quote: "Tôi đâu có chậm. Tôi chỉ chưa xong thôi."
by: "Một con ốc sên trên dây đò, tuần thứ ba"
---

Phải có ai đó mang sợi dây chuông sang sông, và trong nhà đò chỉ có mèo Euclid là không hỏi để làm gì. Bà Fenoth, người lái đò, muốn treo một quả chuông trong nhà để khách ở bờ bên kia giật được. Vậy là phải kéo một sợi dây mảnh dọc theo dây đò, tới tận cánh cổng ở bến. Bà buộc một đầu vào chuông, đầu kia buộc vào mèo, rồi chỉ tay. Euclid lên đường.

Từ chỗ xuất phát đến cổng là hơn $141$ mét một chút. Mèo mà biết có người đang nhìn thì đi rất đúng mực: bước nào cũng $25$ xentimét, đều tăm tắp. Được năm bước, chú ngồi xuống ngắm nước. Đi thêm ba bước, chú lại ngồi. "Chẳng bao giờ tới đâu," Oliver nói. "Bước như thế thì sông này rộng quá."

Liệu có bước chân nào ngắn đến nỗi không qua nổi một con sông không?

## Bước ngắn hơn nữa

Mèo đã ngồi thì chỉ còn một cách, và Alice làm đúng cách ấy: cô bé đếm tiếp thay cho chú.

| Độ dài một bước | Số bước để vượt qua cổng |
|---:|---:|
| 25 cm | 566 |
| 10 cm | 1.415 |
| 1 cm | 14.143 |
| 1 mm | 141.422 |

Sau $565$ bước $25$ xentimét, chú ở mét thứ $141{,}25$. Sau $566$ bước, chú ở mét thứ $141{,}50$, và cánh cổng nằm giữa hai dấu chân ấy. Bước ngắn hơn thì phải bước nhiều hơn, nhưng bao giờ cũng có một số bước đủ để qua cổng. Con ốc sên đã bò trên chính sợi dây này ba tuần nay có thể yên lòng.

![Hình 1. Chú mèo trên dây. Cánh cổng nằm giữa dấu chân thứ 565 và dấu chân thứ 566.](figs/01-vi.svg)

Oliver chưa chịu. Bốn dòng thì chưa nói được gì về dòng thứ năm. Mà Alice tìm ra các số ấy bằng cách nào? Cô lấy quãng đường chia cho độ dài một bước. Với $25$ xentimét thì được khoảng $565{,}7$, rồi cô lấy số nguyên kế tiếp. Nhưng làm vậy là dùng ngay điều đang phải hỏi. Kết quả phép chia là một điểm nào đó trên trục số. Ai bảo rằng phía sau điểm ấy còn một số nguyên? Biết đâu ở rất xa có những điểm mà các số $1,2,3$ v.v. không bao giờ tới.

Vậy đây là điều cần xét, và nó có tên hẳn hoi. Nếu $a$ là một độ dài lớn hơn $0$ và $b$ là một độ dài bất kỳ, thì có một số nguyên $n$ để $na>b$. Đó là **tính chất Archimedes**. Nói theo kiểu nhà đò: bước đều nhau thì ngắn mấy rồi cũng vượt qua mọi điểm.

## Thêm một bước

Giả sử điều ấy sai. Khi đó có một điểm mà chú mèo không bao giờ vượt qua, dù cứ đi mãi bằng những bước $25$ xentimét. Dấu chân chú nằm ở mét $0{,}25$, rồi $0{,}5$, rồi $0{,}75$, cứ thế mãi, mà không dấu nào ở xa hơn điểm ấy. Vậy tập hợp các dấu chân không rỗng, và có cận trên.

Đúng trường hợp này thì nhà đò đã có quy tắc. Đó là tấm bảng thứ mười hai, tấm cuối cùng trên tường, tiên đề về tính đầy đủ: tập hợp không rỗng mà có cận trên thì có cận trên bé nhất. Vậy có một điểm đầu tiên mà không dấu chân nào vượt qua. Alice hỏi Oliver điểm ấy ở đâu, và cậu đáp là ở mét thứ $100$, vì số ấy trông gọn gàng.

"Được," Alice nói. "Thế thì $99{,}75$ không phải là điểm như vậy." Mét $99{,}75$ nằm trước mét $100$, mà mét $100$ mới là điểm đầu tiên. Vậy đã có một dấu chân ở quá mét $99{,}75$. Bây giờ chú mèo đứng dậy, bước thêm một bước. Một bước là $25$ xentimét. Lúc nãy chú đã quá mét $99{,}75$, nên lúc này chú đã quá mét $100$. Thế nhưng ta vừa bảo không dấu chân nào vượt qua mét $100$!

![Hình 2. Nếu s là điểm đầu tiên mà không dấu chân nào vượt qua thì có một dấu ở quá s − a. Dấu tiếp theo ở quá s.](figs/02-vi.svg)

Số $100$ chẳng góp công gì ở đây. Gọi điểm đầu tiên mà không dấu chân nào vượt qua là $s$, gọi độ dài một bước là $a$. Khi đó $s-a$ nằm trước $s$, nên đã có dấu chân vượt qua: $na>s-a$. Dấu chân tiếp theo ở

$$(n+1)a=na+a>(s-a)+a=s.$$

Vậy $s$ bị vượt qua. Điều ấy không thể có, nên điều giả sử là sai, và chú mèo vượt qua được mọi điểm.

Oliver nhìn ra sông. Euclid quả thật vừa đứng dậy.

## Những bước đều nhau

Ta có dùng đến việc các bước đều nhau không? Chuyện này Oliver trả lời được bằng kinh nghiệm. Sáng nay có một chiếc bánh rán, và cậu đã hứa sẽ để phần. Cậu ăn một nửa. Rồi cậu ăn nửa phần còn lại, rồi lại một nửa của phần còn lại sau đó. Cậu bảo mình có thể ăn như thế cả ngày mà vẫn không thất hứa.

Cậu nói đúng. Sau lần đầu cậu đã ăn $1/2$ chiếc bánh, sau lần thứ hai là $3/4$, sau lần thứ ba là $7/8$. Mỗi lần, phần còn lại giảm một nửa, nên không bao giờ bằng $0$. Số lần ăn không có tận cùng, vậy mà cộng lại vẫn không qua nổi một chiếc bánh.

![Hình 3. Những miếng giảm dần một nửa không bao giờ vượt qua 1. Những miếng đều nhau thì vượt, dù mỗi miếng chỉ là một phần mười.](figs/03-vi.svg)

Trong chứng minh, chỗ yếu cũng nằm ở đó. Từ một điểm đã quá $s-a$, bước tiếp theo phải đưa chú mèo qua $s$, và muốn thế thì bước ấy phải dài đủ $a$. Nếu bước sau được phép ngắn hơn thì chú có thể hụt. Bước đầu ngắn bao nhiêu cũng được, miễn là các bước sau đừng ngắn dần đi.

Thế quy tắc thứ mười hai có thật sự cần không? Một điều đơn sơ như vậy tưởng phải suy ra được từ các quy tắc cộng, nhân và so sánh thông thường. Giáo sư Abel biết một xứ mà ở đó điều ấy sai. Các số ở xứ này là những người đi bộ, kể cả mấy bác chỉ đứng im. Số $3$ là một bác đứng mãi ở vạch $3$. Số $t$ là một chị đi đều chân, ở thời điểm $t$ thì chị đến vạch $t$. So hai người thì xem về lâu về dài: ai dẫn trước kể từ một lúc nào đó và dẫn mãi, người ấy lớn hơn.

![Hình 4. Xứ của những người đi bộ. Người đi vượt qua 1, qua 2, qua 3, và cứ thế vượt qua từng người đứng im.](figs/04-vi.svg)

Cho chị $t$ đua với bác đứng ở $1000$. Suốt một thời gian dài bác ấy dẫn trước. Nhưng ở mọi thời điểm sau $1000$ thì chị dẫn trước, và chị không quay lại. Vậy $t>1000$, và chỉ cần đợi lâu hơn, chị thắng cả bác đứng ở một triệu. Bây giờ đến lượt $\frac1t$. Người này xuất phát từ rất xa rồi đi vào. Ở thời điểm $1000$, người ấy đứng ở vạch $\frac1{1000}$. Sau đó người ấy còn gần $0$ hơn nữa, nhưng không bao giờ tới $0$. Vậy $\frac1t$ bé hơn $\frac1{1000}$ mà vẫn lớn hơn $0$. Ở thời điểm $0$ thì $\frac1t$ chưa đứng ở đâu cả, nhưng không sao, vì cuộc đua này chỉ tính về lâu về dài.

Những người đi bộ có thể cộng, trừ, nhân, chia cho nhau. Ta chỉ nhận những người mà vị trí tính được từ $t$ bằng các phép tính ấy, như $t^2+1$ hay $\frac1t$. Trong hai người như thế, có chắc sẽ có một người dẫn mãi không? Có. Hiệu của hai người là một đa thức chia cho một đa thức, mà đa thức chỉ có một số nghiệm nhất định. Qua khỏi nghiệm cuối cùng của tử và của mẫu, hiệu ấy không đổi dấu nữa. Vậy xứ này có thứ tự, và mười một quy tắc đầu đều đúng. Nhưng chị $t$ vượt qua $1$, qua $2$, qua $3$, qua mọi số nguyên khác. Ở xứ này, các bước $1,2,3$ v.v. không bao giờ vượt qua $t$.

## Không số nào quá bé

Trên sợi dây của ta thì khác. Điều đó dùng được vào việc gì, cứ đánh cuộc một ván thì biết. Oliver nói một số lớn hơn $0$, bé đến đâu tùy cậu. Alice phải đáp bằng một số nguyên $n$ sao cho $\frac1n$ còn bé hơn nữa.

| Oliver nói | Alice đáp | Vì |
|---:|---:|---|
| 0,3 | 4 | 1/4 = 0,25 |
| 0,01 | 101 | 1/101 khoảng 0,0099 |
| 0,003 | 334 | 1/334 khoảng 0,00299 |

Lần nào cô cũng đáp được. Gọi số của Oliver là $\varepsilon$. Đây là một chữ cái Hy Lạp, đọc là "ép-xi-lon", và người ta quen dùng nó cho một số lớn hơn $0$ mà người khác được chọn bé đến đâu tùy ý. Khi $n$ đủ lớn thì $n$ bước dài $\varepsilon$ vượt qua $1$. Chia hai vế của $n\varepsilon>1$ cho $n$, ta được $\frac1n<\varepsilon$. Vậy trên dây không có số nào lớn hơn $0$ mà lại bé hơn mọi phân số $1,\frac12,\frac13$ v.v. Ở xứ của những người đi bộ thì có một số như thế, chính là $\frac1t$. Còn sợi dây của ta không có số nào bé vô cùng.

![Hình 5. Các điểm 1/n với n từ 1 đến 20. Oliver kẻ vạch ở 0,3, và từ n = 4 trở đi mọi điểm đều nằm dưới vạch.](figs/05-vi.svg)

Từ đó còn có thêm một điều. Các số $1,2,3$ v.v. vượt qua mọi điểm ở phía trước, còn $-1,-2,-3$ v.v. đi về hướng kia thì vượt qua mọi điểm ở phía sau. Vậy mỗi số $x$ trên trục nằm giữa hai số nguyên đứng cạnh nhau. Số ở bên trái, hoặc chính $x$ nếu $x$ là số nguyên, gọi là **phần nguyên** của $x$, viết là $\lfloor x\rfloor$. Chẳng hạn $\lfloor2{,}7\rfloor=2$. Phía sau chỗ xuất phát thì phải cẩn thận: $\lfloor-2{,}7\rfloor=-3$, vì $-2$ đã nằm bên phải $-2{,}7$ rồi.

![Hình 6. Phần nguyên là số nguyên ở bên trái, dù x nằm phía nào của số 0.](figs/06-vi.svg)

## Vệt hắc ín

Quãng giữa sông, trên dây có một vệt hắc ín còn ướt. Vệt ấy kéo từ mét $71{,}10$ đến mét $71{,}40$, tức là dài $30$ xentimét, cỡ một chiếc giày. Alice gọi với theo, nhưng gọi mèo có bao giờ dễ. Vả lại Euclid cũng chẳng làm gì được. Các dấu chân của chú cách nhau $25$ xentimét. Nếu dấu này còn ở trước vệt thì dấu kế tiếp chưa thể sang hẳn phía sau. **Bước ngắn hơn vệt thì thế nào cũng giẫm vào vệt.**

| | Dấu cuối trước vệt | Dấu trong vệt | Dấu tiếp theo |
|---|---:|---:|---:|
| Lúc đi, từ chỗ xuất phát | 71,00 | 71,25 | 71,50 |
| Lúc về, từ cánh cổng | khoảng 71,42 | khoảng 71,17 | khoảng 70,92 |

Lúc về, chú xuất phát từ cánh cổng, nên các dấu chân không rơi vào những điểm lúc đi. Trông chú có vẻ hy vọng lắm.

::: {.verse}
**Vệt đen trên dây**

| Giữa dây có một vệt
| Dài hơn một bước mèo.
| Dưới dây là sông rộng,
| Vòng tránh lối nào theo?
|
| Một chân vừa đặt xuống
| Dính chặt, gỡ mới ra.
| Lúc về đi lối cũ,
| Lại dính, chạy về nhà.
|
| Mèo đen, hắc ín đen,
| Soi đèn cũng chịu thôi.
| Nhìn khăn bàn mới biết
| Ai vừa ghé qua chơi.
|
| Qua đĩa bơ, qua bánh,
| Dấu chân rõ rành rành,
| Rồi dừng, còn dinh dính,
| Trên nệm ai mới toanh.
:::

![Hình 7. Vệt hắc ín từ mét 71,10 đến mét 71,40, các dấu chân lúc đi và các dấu chân lúc về.](figs/07-vi.svg)

Giờ hãy quên chú mèo một lát mà nhìn các dấu chân. Tính theo sải sông, mỗi bước dài $\frac1{400}$, nên lúc đi, dấu nào cũng nằm ở một phân số. Dấu trong vệt hắc ín nằm ở $\frac{285}{400}$. Một vệt bất kỳ từ $x$ đến $y$, dù ngắn đến đâu, cũng làm được như vậy. Theo cuộc đánh cuộc lúc nãy, có một $n$ sao cho $\frac1n$ bé hơn độ dài $y-x$. Bạn đi từ $0$ bằng những bước $\frac1n$ thì sẽ giẫm vào vệt ấy. Vậy **giữa hai điểm bất kỳ trên dây luôn có một phân số**. Người ta nói các phân số **trù mật** trên trục số. Cắt vệt ấy làm hai, hay làm một trăm, thì trong mỗi mảnh lại có một phân số, nên phân số ở đó nhiều vô tận.

Lúc về, chú đi từ cánh cổng, mà cổng không nằm ở phân số nào. Gọi vị trí của cổng là $g$. Dấu chân trong vệt nằm ở $g-\frac{281}{400}$, và số này không thể là phân số, vì nếu phải thì cộng thêm $\frac{281}{400}$ ta sẽ được $g$ là phân số. Vệt ngắn hơn thì ta bước ngắn hơn. Chọn $n$ sao cho $\frac1n$ ngắn hơn vệt, rồi lại đi bằng những bước $\frac1n$, nhưng lần này đi từ cánh cổng, tiến hay lùi tùy vệt nằm ở phía nào. Thế nào cũng có một dấu rơi vào vệt. Dấu ấy ở $g-\frac mn$ hoặc $g+\frac mn$, và cũng vì lẽ vừa rồi, nó không phải là phân số. Vậy trong mỗi vệt cũng có một số không phải là phân số. Trên sợi dây này, hai loại ấy không rời nhau nửa bước.

Cây thước dùng được ngay nửa đầu của điều này. Thước chia đến phần mười milimét thì phần lớn độ dài không có vạch, vậy mà không bao giờ sai quá một phần mười. Ai muốn sai ít hơn thì chia vạch nhỏ hơn, và muốn nhỏ đến đâu cũng có phân số.

## Con đường đã đi

![Hình 8. Từ một bước chân đến hai loại số trong mỗi vệt.](figs/08-vi.svg)

Đến tối, sợi dây chuông đã nằm đúng chỗ, và nhìn mặt bàn thì không ai phải hỏi vừa có ai đi qua. Con mèo của cả nhà đã đúng, còn Oliver thì sai. Alice nghĩ như thế đáng được thêm một bài thơ, lần này không dính hắc ín:

::: {.verse}
**Thêm một bước**

| Người ta kể có chốn
| Xa lắm, ở cuối dây.
| Đi bao nhiêu cũng thiếu,
| Chưa ai qua chốn này.
|
| Nhưng có người đến sát,
| Chỉ còn kém gang tay.
| Nhấc chân, thêm một bước,
| Đã qua rồi, ô hay!
|
| Bước ngắn thì cứ ngắn,
| Sông rộng mặc sông sâu.
| Miễn bước sau, bước trước
| Vẫn dài y như nhau.
:::

Oliver thì mải nhìn cánh cổng. Trên sợi dây cũ, ở đó vẫn chưa có vạch. Sợi dây mới trong thùng thì làm theo quy tắc thứ mười hai, nên có một vạch ở điểm đầu tiên mà không phân số nào có bình phương bé hơn $2$ vượt qua. Nhưng bình phương của chính vạch ấy là bao nhiêu? Bà Fenoth bảo bà không biết. Có điều sau nhà đò có một kẻ rất để tâm đến những thứ hình vuông, và kẻ ấy có sừng.

## Bí mật toán học

> **Tính chất Archimedes.** Cho hai số thực $a>0$ và $b$. Khi đó có một số nguyên dương $n$ sao cho $na>b$. Nói riêng, với mọi số thực $x$ có một số nguyên $n>x$.
>
> **Phân số bé.** Với mọi $\varepsilon>0$ có một số nguyên $n\ge1$ sao cho $\frac1n<\varepsilon$. Khi đó $\frac1m<\varepsilon$ với mọi $m\ge n$.
>
> **Phần nguyên.** Với mỗi số thực $x$ có đúng một số nguyên $\lfloor x\rfloor$ thỏa mãn $\lfloor x\rfloor\le x<\lfloor x\rfloor+1$.
>
> **Tính trù mật.** Giữa hai số thực $x<y$ bất kỳ có một số hữu tỉ và một số vô tỉ, do đó có vô số số mỗi loại.
>
> Tính chất Archimedes không suy ra được chỉ từ các quy tắc của trường sắp thứ tự. Chứng minh phải dùng tiên đề về tính đầy đủ.

Cách đọc các ký hiệu: $na$ là $n$ bước, mỗi bước dài $a$. Hai dấu ngoặc $\lfloor\ \rfloor$ có móc ở phía dưới, vì chúng làm tròn xuống. Số **hữu tỉ** là phân số, còn số **vô tỉ** là số thực không phải phân số.

Muốn tìm một phân số giữa $x$ và $y$, ta đi đúng như chú mèo: chọn $n$ có $\frac1n<y-x$, rồi đặt $m=\lfloor nx\rfloor+1$, là số thứ tự của dấu chân đầu tiên vượt qua $x$. Dấu chân ngay trước đó chưa vượt qua $x$, nên

$$x<\frac mn\le x+\frac1n<y.$$

Nếu chỉ có phân số thì tính chất Archimedes vẫn đúng, và khi ấy không cần đến quy tắc thứ mười hai: phân số $\frac pq$ với $p,q>0$ không lớn hơn $p$, nên $p+1$ đã vượt qua nó. Xứ của những người đi bộ theo đúng mười một quy tắc nhưng không theo quy tắc thứ mười hai. Ở đó tập $1,2,3$ v.v. có cận trên $t$, nhưng $t-1$ và $t-2$ cũng là cận trên, và không có cận trên nào bé nhất.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Tính chất Archimedes | Chú mèo đứng dậy bước thêm một bước | Biết rằng bước đều thì sẽ tới |
| Bước ngắn dần | Nửa phần bánh còn lại | Thấy vì sao phải có chữ "đều" |
| $\frac1n<\varepsilon$ | Những điểm chìm xuống dưới mọi vạch kẻ | Thắng các cuộc đánh cuộc về số bé |
| $\lfloor x\rfloor$ | Số nguyên đứng bên trái | Đếm số bước trọn vẹn |
| Trù mật | Bước ngắn hơn vệt | Tìm một phân số trong mỗi khe |

## Thử nghĩ xem

1. Oliver nói số $0{,}0007$. Alice có thể đáp bằng số $n$ bé nhất là bao nhiêu?
2. Một vệt kéo từ $0{,}20$ đến $0{,}25$ sải. Nếu lấy $n$ bé nhất dùng được, cách đi của chú mèo cho ta phân số nào? Trong vệt có phân số nào đơn giản hơn không?
3. Một con ốc sên ngày đầu bò $1$ mét, ngày thứ hai nửa mét, ngày thứ ba một phần tư mét, cứ thế mãi. Con ốc sên thứ hai mỗi ngày bò $1$ xentimét. Con nào vượt qua được vạch $3$ mét, và vào ngày nào?

::: {.answers}
**Lời giải.** 1. $1/0{,}0007$ khoảng $1428{,}6$, nên $n=1429$. 2. Vệt dài $0{,}05=\frac1{20}$, mà bước phải ngắn hơn, nên $n=21$. Khi đó $21\cdot0{,}20=4{,}2$, số nguyên kế tiếp là $5$, và dấu chân nằm ở $\frac5{21}$, khoảng $0{,}238$. Đơn giản hơn thì có $\frac29$, khoảng $0{,}222$. Cách này cho ta một phân số, chứ không hứa đó là phân số đơn giản nhất. 3. Con thứ nhất không bao giờ tới. Con ấy luôn ở dưới $2$ mét, vì mỗi ngày chỉ bớt được một nửa quãng còn thiếu để đủ $2$ mét. Con thứ hai tới đúng $3$ mét sau $300$ ngày và vượt qua vào ngày thứ $301$.
:::

## Ghi chú lịch sử

**Nhiều hơn mọi hạt cát.** Archimedes, người thành Syracuse, viết một tác phẩm nhỏ tên là "Người đếm cát" và đề tặng Gelon, con trai vua Hieron. Ông nghĩ ra cách gọi tên những số lớn đến $8\times10^{63}$, rồi lập luận rằng số ấy còn nhiều hơn số hạt cát lấp đầy cả vũ trụ. Tính chất trong câu chuyện này mang tên ông, nhưng ông lại ghi công cho một người đi trước là Eudoxus. Trong bộ Cơ sở của Euclid, tính chất ấy nằm ở Quyển V: hai đại lượng có tỉ số với nhau khi lấy đại lượng này nhiều lần thì có thể vượt qua đại lượng kia. Hạt cát và vũ trụ có tỉ số như thế. Chỉ cần đặt xuống từng hạt một, hạt nào cũng to bằng nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Archimedes of Syracuse" và "Eudoxus of Cnidus", MacTutor History of Mathematics Archive.*
