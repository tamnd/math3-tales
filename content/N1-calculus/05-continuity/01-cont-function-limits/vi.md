---
title: Lỗ thủng trên tờ giấy
form: 2
quote: "Đúng trưa tôi nhìn thấy một cái lỗ. Bốn mươi năm nay tôi chưa viết sai chính tả chữ ấy lần nào."
by: "Gelsoth, người giữ trạm đo nước"
---

Theo sổ sách của trạm đo nước thì suốt bốn mươi năm qua, cứ đến đúng trưa là sông Dài không có mực nước. Lúc mười hai giờ kém năm còn có, mười hai giờ năm lại có. Riêng ở dòng dành cho đúng trưa, trên cả 14 610 trang, cùng một nét chữ cẩn thận đã ghi cùng một chữ: *lỗ*.

Nét chữ ấy là của ông Gelsoth, người giữ trạm. Dưới sàn nhà ông có một cái giếng thông với sông bằng một đường ống, nên nước trong giếng luôn đứng ngang với nước ngoài sông. Trên mặt nước là một chiếc phao. Phao đội một thanh mảnh, đầu thanh gắn cây bút, và cây bút viết lên tờ giấy cuốn quanh một cái trống. Mỗi ngày trống quay đúng một vòng. Mọi thứ đều ổn, trừ một chỗ: hai mép giấy gặp nhau đúng vào lúc trưa, ở đó có một sợi dây đồng giữ chúng nằm yên. Lúc sợi dây đi ngang qua, cây bút viết lên đồng.

![Hình 1. Trạm đo nước. Nước dâng thì bút dâng theo. Đúng trưa, sợi dây đồng đi ngang qua ngòi bút.](figs/01-vi.svg)

Dây thật thì che mất chừng một phút. Trong truyện này, ta cứ cho rằng nó mảnh như một đường thẳng trong hình học, chỉ che đúng lúc giữa trưa và không che thêm một khoảnh khắc nào khác.

"Tôi thấy gì thì ghi nấy," ông Gelsoth nói. Giá có gì hay hơn chữ *lỗ* thì ông đã vui lòng ghi. Nhưng ông chưa gặp ai làm cho ông tin chắc được vào một mực nước mà không ai trông thấy. Liệu có cách nào không, nếu không được đụng đến sợi dây?

## Hỏi những phút lân cận

Alice đem tờ giấy hôm thứ Hai ra bên cửa sổ. Cô bé gọi $t$ là số giờ tính từ trưa, nên $t=-1$ là mười một giờ và $t=1$ là một giờ chiều. Rồi cô đọc các mực nước, mỗi lần lại sát sợi dây thêm một chút.

![Hình 2. Tờ giấy hôm thứ Hai. Vòng tròn rỗng đánh dấu chỗ duy nhất bị sợi dây che.](figs/02-vi.svg)

| Cách trưa bao nhiêu giờ | 1 | 0,5 | 0,1 | 0,01 |
|---|---:|---:|---:|---:|
| Mực nước trước trưa (cm) | 237 | 238,25 | 239,61 | 239,9601 |
| Mực nước sau trưa (cm) | 245 | 242,25 | 240,41 | 240,0401 |

Hàng trên leo dần lên $240$, hàng dưới hạ dần xuống $240$. Cả đường cong, trừ đúng lúc trưa, đi theo quy tắc

$$h(t)=240+4t+t^2$$

Nhìn vào đó thì tưởng như đã xong chuyện. Có điều một cái bảng chỉ dài bằng lòng kiên nhẫn của người lập ra nó. Giữa mốc $0{,}01$ và giữa trưa vẫn còn vô số khoảnh khắc chưa ai hỏi tới.

## Vết mực có ý kiến

Oliver nghĩ có cách nhanh hơn. Mực nước lúc trưa là cái gì nằm ở chỗ giữa trưa, vậy chỉ cần nhìn vào đó. Cậu đưa kính lúp lên sợi dây, và quả nhiên ở đó có một thứ: một vết mực cũ, nằm đúng vạch $318$ xen-ti-mét. Cậu ghi luôn vào sổ. Đến ông Gelsoth cũng hài lòng, vì Oliver chỉ ghi điều mình thấy.

![Hình 3. Vết mực nằm đúng lúc trưa, nhưng nó không thuộc về đường cong.](figs/03-vi.svg)

Lúc ấy Alice nhìn thấy cái vạch trên tường, ghi rằng bậc cửa nhà này ở mức $300$. Nếu Oliver đúng thì trưa hôm đó sông đã vào nhà, đứng sâu $18$ xen-ti-mét giữa bếp, rồi rút đi ngay trong khoảnh khắc ấy mà không làm ướt con mèo. Đúng trưa hôm đó ông Gelsoth lại đang ngồi trong bếp với đĩa súp. Ông gạch dòng chữ ấy đi.

Vết mực trên sợi dây chỉ cho ta biết về sợi dây. Một sợi dây sạch trơn cũng thế, và dù có ai sơn lên đó một con số đúng thì cũng vẫn thế. Từ giờ, ta không hỏi chính chỗ ấy nữa. Ta chỉ hỏi những khoảnh khắc ở lân cận nó.

::: {.verse}
**Dòng chữ lúc trưa**

| Kém năm bút vẫn đều tay,
|     Hơn năm bút lại ghi dày mấy dòng.
| Đúng trưa giấy thủng một vòng,
|     Hỏi sông cao thấp, giấy không trả lời.
|
| Mực rơi mách nước ngập rồi,
|     Con mèo khô ráo vẫn ngồi liếm chân.
| Muốn hay, hỏi phút ở gần,
|     Đôi bên kể lại mười phần như nhau.
:::

## Ván cược

Những phút lân cận phải nói giống nhau. Nhưng chúng không thể cùng nói một con số chính xác, vì mỗi lúc nước lại đứng ở một mức hơi khác. Điều chúng cùng nói là: tôi ở gần $240$, và càng gần trưa thì tôi càng gần $240$. Giáo sư Abel biến câu ấy thành một ván cược.

Ông Gelsoth đi trước. Ông nêu một sai số cho phép, nhỏ bao nhiêu tùy ý, chẳng hạn $1$ xen-ti-mét. Alice đi sau. Cô đáp bằng một khoảng thời gian ở hai bên giữa trưa, chẳng hạn $0{,}2$ giờ, tức là $12$ phút mỗi bên. Bây giờ ông Gelsoth được chọn bất cứ lúc nào trong khoảng ấy, trừ đúng trưa. Nếu mực nước lúc đó cách $240$ chưa đến $1$ xen-ti-mét thì Alice thắng.

![Hình 4. Hai ván cược trên cùng một đường cong. Dải màu cam là sai số, dải màu xanh là khoảng thời gian. Trong dải xanh, đường cong không ra khỏi dải cam.](figs/04-vi.svg)

| Ông Gelsoth nêu | Alice đáp | Trong khoảng đó, mực nước nằm giữa |
|---|---|---|
| 5 cm | 1 giờ | 237 và 245 |
| 1 cm | 0,2 giờ, tức 12 phút | 239,24 và 240,84 |
| 0,1 cm | 0,02 giờ, tức 72 giây | 239,9204 và 240,0804 |

Có một lần hai người chơi thử theo thứ tự ngược lại. Alice phải chọn khoảng thời gian trước, và cô chọn $0{,}2$ giờ. Khi ấy ông Gelsoth mới nêu $0{,}1$ xen-ti-mét, ngó vào lúc $t=0{,}1$, thấy $240{,}41$, rồi chìa tay nhận tiền. Không khoảng thời gian nào chống đỡ được một sai số đến sau. Sai số phải nêu trước, còn khoảng thời gian thì được chọn tùy theo sai số.

Thắng ba ván thì vẫn mới là ba ván. Ông Gelsoth lúc nào cũng nêu được số nhỏ hơn, và từ giờ đến bữa tối ông rất rảnh. Alice bèn tìm một quy tắc đáp được mọi con số ông có thể nói ra. Mực nước cách $240$ bao xa?

$$h(t)-240=4t+t^2=t\,(4+t)$$

Trong vòng một giờ quanh trưa, $t$ nằm giữa $-1$ và $1$, nên $4+t$ nằm giữa $3$ và $5$. Vậy mực nước không bao giờ cách $240$ quá $5$ lần khoảng cách đến trưa. Nếu khoảng cách đến trưa nhỏ hơn một phần năm của sai số, thì $5$ lần khoảng cách ấy nhỏ hơn cả sai số, và ván cược thắng. Với $1$ xen-ti-mét, quy tắc cho $0{,}2$ giờ, với $0{,}1$ xen-ti-mét nó cho $0{,}02$ giờ, đúng như trong bảng. Sai số nào lớn hơn $5$ xen-ti-mét thì một giờ là đủ.

Alice viết quy tắc lên một tấm thẻ, treo lên tường rồi vào bếp phụ nấu súp. Cô không cần ngồi đó nữa. Dù ông Gelsoth nêu số nào, bất cứ ai cầm tấm thẻ ấy cũng thắng, và chính vì thế nó là một chứng minh. Khoảng thời gian ngắn hơn trên thẻ thì cũng thắng, nên chẳng cần đi tìm khoảng dài nhất.

Số $240$ được gọi là **giới hạn** của mực nước khi tiến đến giữa trưa. Người ta thường viết sai số là $\varepsilon$, chữ Hy Lạp đọc là epsilon, và viết khoảng thời gian là $\delta$, chữ Hy Lạp đọc là delta. Bằng ký hiệu:

$$\lim_{t\to0}h(t)=240$$

Đọc là "giới hạn của $h(t)$, khi $t$ tiến đến $0$, bằng $240$". Ông Gelsoth cầm bút, ghi vào dòng dành cho giữa trưa: *lỗ, giới hạn 240*.

Có thể có hai giới hạn không? Giả sử có người cũng thắng mọi ván như thế với số $239$. Hãy nêu nửa xen-ti-mét cho cả hai người, rồi chọn một lúc nằm trong cả hai khoảng thời gian. Mực nước lúc ấy cách $239$ chưa đến nửa xen-ti-mét, và cách $240$ cũng chưa đến nửa xen-ti-mét. Thế thì hai số này cách nhau chưa đến một xen-ti-mét, mà rõ ràng chúng cách nhau đúng một. Với hai số khác nhau bất kỳ, một nửa khoảng cách giữa chúng cũng làm được việc ấy. Vì vậy có nhiều nhất là một giới hạn.

Ván cược cần có chỗ để hỏi. Nếu cây bút chỉ viết từ sáng đến chín giờ, thì trong khoảng một giờ quanh trưa chẳng có gì, và số nào trên đời cũng thắng. Bởi vậy ta chỉ nói đến giới hạn ở những chỗ có giá trị được ghi ở gần nó đến mức nào tùy ý.

## Hôm thứ Sáu có hai câu trả lời

Hôm thứ Sáu, người ta mở cửa đập đúng lúc đồng hồ điểm mười hai tiếng. Trước trưa nước đứng ở $230$, sau trưa ở $238$. (Cửa đập thật thì phải mất một lúc. Ta cho cửa này mở ngay tức khắc.)

![Hình 5. Tờ giấy hôm thứ Sáu. Bên nào cũng nói chắc chắn, và hai bên nói khác nhau.](figs/05-vi.svg)

Nếu ông Gelsoth chỉ hỏi những lúc trước trưa, ông được **giới hạn trái** là $230$. Nếu chỉ hỏi những lúc sau trưa, ông được **giới hạn phải** là $238$. Ta viết chúng với một dấu nhỏ trên số không:

$$\lim_{t\to0^-}h(t)=230,\qquad\lim_{t\to0^+}h(t)=238$$

Lấy số ở giữa, $234$, có được không? Hãy nêu sai số $4$. Khoảng thời gian dù ngắn đến đâu cũng chứa cả lúc trước trưa lẫn lúc sau trưa, nên số phải tìm cách $230$ chưa đến $4$, mà cách $238$ cũng chưa đến $4$. Nhưng hai mực nước này cách nhau $8$, không số nào chiều được cả hai. Tờ giấy thứ Sáu không có giới hạn lúc trưa. Giới hạn tồn tại khi và chỉ khi giới hạn trái và giới hạn phải đều tồn tại và là cùng một số.

## Ở rất xa, và không có điểm dừng

Giới hạn không nhất thiết phải chờ ở giữa trưa. Sau đỉnh lũ, sông rút dần, và $t$ ngày sau mực nước là $200+\dfrac{90}{t+1}$.

![Hình 6. Những ngày sau đỉnh lũ. Với sai số 10, Alice đáp: ngày thứ 8.](figs/06-vi.svg)

Sau $2$ ngày nước ở mức $230$, sau $8$ ngày ở $210$, sau $89$ ngày ở $201$. Không ngày nào nước đứng đúng ở $200$, thế mà $200$ vẫn là giới hạn. Ở đây không ai đáp bằng một khoảng thời gian quanh đích được, vì đích không nằm ở đâu cả. Alice đáp bằng một ngày, và mọi lúc sau ngày ấy đều phải đạt. Với $10$ xen-ti-mét, cô nói ngày thứ $8$. Với $\varepsilon$ bất kỳ, cô nói ngày $\dfrac{90}\varepsilon-1$, vì từ đó về sau phân số kia nhỏ hơn $\varepsilon$. Ta viết $\lim\limits_{t\to\infty}h(t)=200$. Nếu mỗi sáng ông Gelsoth chỉ ngó mặt nước một lần thì các số ông ghi tạo thành một dãy, và đây chính là ván cược mà ta đã gặp khi học về dãy số.

Cũng có khi chẳng có số nào để đến gần. Ngọn lửa nhỏ xíu, lại gần một nửa thì thấy sáng gấp bốn: cách $x$ mét, độ sáng của nó bằng $\dfrac1{x^2}$ lần độ sáng khi đứng cách một mét. Bạn đòi độ sáng $100$ ư? Vào gần hơn $\frac1{10}$ mét là vượt. Bạn đòi $K$ bất kỳ thì chỉ cần vào gần hơn $\frac1{\sqrt K}$ mét. Ta viết $\lim\limits_{x\to0}\dfrac1{x^2}=\infty$, đọc là "bằng vô cực". Dấu $\infty$ ở đây không phải là một số mà độ sáng đạt tới. Nó nói rằng bạn nêu số nào thì số ấy cũng sẽ bị vượt qua.

## Cái lỗ do phép tính tạo ra

Những cái lỗ như thế không cần đến dây đồng. Thả một hòn đá từ cây cầu cao. Sau $t$ giây, nó rơi được khoảng $5t^2$ mét. Đúng một giây sau khi thả, nó đang rơi nhanh đến đâu? Vận tốc là quãng đường chia cho thời gian, vậy ta lấy một khoảng thời gian ngắn, từ giây thứ $1$ đến giây thứ $t$:

$$\frac{5t^2-5}{t-1}$$

| Đến giây thứ $t$ | 0,9 | 0,99 | 1 | 1,01 | 1,1 |
|---|---:|---:|---:|---:|---:|
| Vận tốc trung bình (mét mỗi giây) | 9,5 | 9,95 | 0/0 | 10,05 | 10,5 |

Khi $t=1$, không có chút thời gian nào trôi qua, đá không rơi thêm chút nào, và công thức bảo $0$ chia cho $0$. Đó là một cái lỗ. Nhưng các giá trị lân cận thì biết câu trả lời. Tử số bằng $5(t-1)(t+1)$, nên với mọi $t$ khác $1$ phân số bằng $5(t+1)$, và nó cách $10$ đúng bằng $5$ lần khoảng cách từ $t$ đến $1$. Tấm thẻ trên tường nhà ông Gelsoth lại thắng.

![Hình 7. Vận tốc trung bình của hòn đá. Công thức không có giá trị ở 1, còn giới hạn ở đó là 10.](figs/07-vi.svg)

Đúng một giây sau khi thả, hòn đá có vận tốc $10$ mét mỗi giây. Giới hạn sinh ra để làm việc này: cho ta vận tốc ở một khoảnh khắc, trong khi ở một khoảnh khắc thì không vật nào kịp nhúc nhích.

## Con đường đã đi

![Hình 8. Thứ tự các bước. Nếu hai bên có hai giới hạn khác nhau thì không có giới hạn.](figs/08-vi.svg)

Ông Gelsoth ghim thêm một tấm thẻ dưới tấm thứ nhất, để không ai chơi sai thứ tự nữa.

::: {.verse}
**Ai nói trước**

| Bạn nói trước, mời ngay:
|     Một gang hay sợi tóc?
| Tôi đáp một khoảng này,
|     Nhìn trưa từ hai góc.
|
| Bạn chọn trái hay phải,
|     Phút nào cũng được thôi.
| Nước mà còn sát mãi
|     Con số của riêng tôi,
|
| Thì cái lỗ giữa trưa
|     Cứ nằm đó thong thả.
| Còn nếu tôi nói bừa
|     Trước bạn, là thua cả.
:::

Trong tủ của ông có một tờ giấy mà ông chưa bao giờ ghi gì lên, kể cả chữ *lỗ*. Hai viên thanh tra đã xem nó, và người nào cũng thắng được khá nhiều ván cược. Nhưng chẳng ai cược hết được mọi ván. Làm sao biết được rằng ở một chỗ nào đó không hề có giới hạn?

## Bí mật toán học

> Cho hàm số $f$ có tập xác định $D$, và cho $a$ là một chỗ mà gần nó bao nhiêu tùy ý cũng có điểm của $D$ khác $a$.
>
> **Giới hạn.** $\lim\limits_{x\to a}f(x)=L$ nghĩa là: với mọi $\varepsilon>0$ tồn tại $\delta>0$ sao cho, với mọi $x$ thuộc $D$,
>
> $$0<|x-a|<\delta\ \Rightarrow\ |f(x)-L|<\varepsilon$$
>
> **Một số duy nhất.** Hàm số có nhiều nhất một giới hạn tại $a$.
>
> **Hai bên.** Với giới hạn trái ta chỉ xét $x<a$, với giới hạn phải ta chỉ xét $x>a$. Nếu gần $a$ có điểm của $D$ ở cả hai bên, thì giới hạn tồn tại khi và chỉ khi hai giới hạn một bên đều tồn tại và bằng nhau.
>
> **Ở vô cực.** $\lim\limits_{x\to\infty}f(x)=L$ nghĩa là: với mọi $\varepsilon>0$ tồn tại số $M$ sao cho $|f(x)-L|<\varepsilon$ với mọi $x>M$ thuộc $D$.
>
> **Giới hạn vô cực.** $\lim\limits_{x\to a}f(x)=\infty$ nghĩa là: với mọi số $K$ tồn tại $\delta>0$ sao cho $f(x)>K$ khi $x$ thuộc $D$ và $0<|x-a|<\delta$.

Cách đọc các ký hiệu: tập xác định $D$ gồm mọi $x$ mà hàm số có giá trị. Ký hiệu $|x-a|$ là khoảng cách giữa $x$ và $a$, dù $x$ ở bên nào. Khoảng cách ấy lớn hơn $0$ nghĩa là $x$ không được trùng với $a$: đó chính là sợi dây đồng. Mũi tên $\Rightarrow$ nói "nếu phần bên trái đúng thì phần bên phải đúng". Chữ "với mọi" là nước đi của ông Gelsoth, chữ "tồn tại" là nước đi của Alice. Hai chữ ấy đứng theo đúng thứ tự của ván cược.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn | Đường cong đi tới vòng tròn rỗng từ cả hai bên | Nói được giá trị đáng lẽ phải có ở chỗ trống |
| Sai số $\varepsilon$, khoảng $\delta$ | Một dải nằm ngang và một dải đứng quanh trưa | Làm cho chữ "gần" trở nên chính xác |
| Giá trị tại chính chỗ ấy | Vết mực nằm tít trên cao | Biết điều gì không cần hỏi |
| Một quy tắc cho mọi ván | Tấm thẻ treo trên tường | Biến một cái bảng thành một chứng minh |
| Giới hạn trái, giới hạn phải | Tờ giấy hôm thứ Sáu | Phát hiện chỗ không có giới hạn |
| Giới hạn ở vô cực | Dải phía trên mức 200 kể từ ngày thứ 8 | Nói xem về lâu dài mọi việc ổn định ở đâu |

## Thử nghĩ xem

1. Một hôm thứ Hai, ông Gelsoth tháo sợi dây ra và thấy đúng trưa cây bút đã ghi $241$, còn mọi lúc khác nó ghi đúng như cũ. Giới hạn bây giờ là bao nhiêu?
2. Trên tờ giấy thứ Hai, ông nêu sai số $2$ xen-ti-mét. Tấm thẻ đáp thế nào? Khoảng một phút mỗi bên có thắng không?
3. Hôm thứ Sáu, có người nói giới hạn là $234$. Ông Gelsoth nêu $10$ xen-ti-mét và thua. Vì sao điều đó chưa chứng tỏ $234$ là giới hạn?

::: {.answers}
**Lời giải.** 1. Vẫn là $240$. Giá trị đúng lúc trưa không bao giờ được hỏi tới, nên nó chẳng giúp mà cũng chẳng hại gì. 2. Một phần năm của $2$ là $0{,}4$ giờ, tức $24$ phút. Một phút cũng thắng, vì mọi lúc trong khoảng ấy đều nằm trong khoảng dài hơn. 3. Phải thắng với mọi sai số, mà $10$ là một sai số quá rộng rãi. Với sai số $4$ thì $234$ thua, vì $230$ và $238$ đều cách nó đúng $4$, chứ không phải ít hơn $4$.
:::

## Ghi chú lịch sử

**Vận tốc cuối cùng.** Năm 1687, trong cuốn *Principia*, Isaac Newton trả lời một lời chê. Có người bảo một vật sắp dừng thì không có vận tốc cuối cùng: trước khi đến nơi, vận tốc ấy chưa phải là cuối cùng, còn khi đã đến nơi thì chẳng còn vận tốc nào. Newton đáp rằng phải hiểu đó là vận tốc đúng vào lúc vật đến nơi, không phải trước, cũng không phải sau. Ông viết rằng có một giới hạn mà vận tốc có thể đạt tới khi chuyển động kết thúc, nhưng không vượt qua được. Chữ $\varepsilon$ thì mãi về sau mới có. Augustin-Louis Cauchy dùng nó năm 1821, đôi khi ông dùng $\delta$. Vận tốc của hòn đá sau đúng một giây cũng là một giới hạn như vậy.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "Limit", và "Earliest Uses of Symbols of Calculus", MacTutor, Đại học St Andrews.*

**Cái giếng bên sông Nile.** Trên đảo Roda ở Cairo có một ngôi nhà giống nhà ông Gelsoth. Giếng của nó thông với sông Nile qua ba đường hầm ở ba độ cao khác nhau. Một cầu thang 45 bậc dẫn xuống, mỗi bậc cao 24 xen-ti-mét, còn ở giữa giếng là một cột đá cẩm thạch chia thành 19 cubit, một đơn vị đo dài thời xưa, chừng nửa mét. Năm nào nước lên tới 16 cubit thì người ta mở con đập và cả thành phố mở hội. Năm nào không tới thì hội bị hủy. Ai đọc mực nước theo bậc thang thì chỉ đáp được sai số 24 xen-ti-mét, muốn nhỏ hơn thì phải nhìn vào cây cột.

*Nguồn: WaterHistory.org, "The Nilometer in Cairo".*
