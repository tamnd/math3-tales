---
title: Sợi dây võng xuống
form: 2
quote: "Tôi căng thẳng được chứ. Chỉ là treo một mình trên ấy thì buồn."
by: "Một sợi dây phơi, khi bị nhắc về dáng đứng"
---

Cái quần đang sạch cho đến lúc Oliver đem phơi. Cậu còn tính trước hẳn hoi. Quần vắt lên dây thì hai ống dài xuống một mét mười. Ngoài sân, cái móc bên trái cao một mét, cái móc bên phải cao một mét bảy mươi lăm, hai móc cách nhau ba mét. Vậy sợi dây lên đều đều bảy mươi lăm phân, và ở chỗ cách móc trái hai mét thì dây cao $1{,}5$ mét. Dưới ống quần còn hở bốn mươi phân. Tính xong, cậu buông tay. Mười phân cuối của cả hai ống quần nằm gọn trong bùn.

Hai đầu dây cậu đều biết chính xác, thế thì sai ở đâu?

![Hình 1. Ngoài sân. Đường đứt nét là phép tính của Oliver. Sợi dây thật nằm thấp hơn, và cái quần đã chạm đất.](figs/01-vi.svg)

## Kéo căng nữa lên

Oliver đổ cho cái nút buộc. Theo cậu, dây kéo đủ căng thì phải thẳng, và cậu kéo đến khi cái móc bên trái kêu cọt kẹt. Dây bớt võng đi một chút, nhưng vẫn võng. Trước khi có thứ gì gãy, Alice lấy một thanh gậy dài gác từ móc này sang móc kia, rồi đo độ cao của cả hai.

| Cách móc trái (m) | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Độ cao của thanh gậy (m) | 1 | 1,25 | 1,5 | 1,75 |
| Độ cao của sợi dây (m) | 1 | 0,75 | 1 | 1,75 |

Các độ cao này khớp với công thức $f(x)=\frac14x^2-\frac12x+1$, và ta sẽ dùng công thức ấy. (Đường cong của dây thật có công thức khác, nhưng mọi điều dưới đây cũng đúng cho nó.) Oliver đã tính độ cao của thanh gậy. Thanh gậy là dây cung nối hai đầu, còn sợi dây phơi thì nằm phía dưới.

Tính độ cao của thanh gậy ở mét thứ hai bằng cách nào? Chỗ ấy là hai đầu dây đem pha với nhau. Nó gần móc phải gấp đôi so với móc trái, nên móc trái được tính một phần ba, móc phải hai phần ba: $\frac13\cdot0+\frac23\cdot3=2$. Độ cao cũng pha theo tỉ lệ ấy: $\frac13\cdot1+\frac23\cdot1{,}75=1{,}5$. Còn sợi dây ở đó chỉ cao $1$ mét.

Chuyện này không riêng gì hai cái móc. Alice kẹp hai cái kẹp quần áo lên dây, ở hai chỗ tùy ý, rồi giơ một thanh gậy ngắn hơn từ kẹp này sang kẹp kia. Đoạn dây ở giữa lại nằm dưới gậy. Một hàm số mà đồ thị không chỗ nào vượt lên trên một dây cung của nó thì gọi là **hàm lồi**. Viết bằng chữ: với hai chỗ $x$, $y$ bất kỳ và phần chia $t$ bất kỳ từ $0$ đến $1$,

$$f\big(tx+(1-t)y\big)\le t\,f(x)+(1-t)\,f(y).$$

Vế trái là độ cao của sợi dây ở chỗ pha, vế phải là hai độ cao đem pha, tức là thanh gậy. Nếu đồ thị không chỗ nào nằm dưới dây cung thì hàm số gọi là **hàm lõm**, chẳng hạn hình cây cầu vồng lên. Đường thẳng thì vừa lồi vừa lõm. Có sách ở trường gọi ngược lại, nên bạn đừng nhớ bằng chữ mà hãy nhớ bằng Hình 2: trong cuốn sách này, đường cong lồi nằm dưới dây cung.

![Hình 2. Sợi dây và dây cung của nó. Với phần chia một phần ba, dây cung ở độ cao 1,5 còn sợi dây ở độ cao 1.](figs/02-vi.svg)

::: {.verse}
**Dây phơi**

| Dây căng từ móc sang tường,
| Kéo cho hết sức vẫn thường võng xuôi.
| Đặt thanh gậy thẳng lên rồi,
| Dây nằm ở dưới, gậy ngồi ở trên.
| Chọn hai cái kẹp hai bên,
| Dây kia vẫn chẳng bò lên ngang bằng.
| Ống quần quệt đất, biết chăng,
| Vì ai tính thẳng, cho rằng dây ngay.
:::

## Độ dốc chỉ có thể lớn lên

"Lồi" không có nghĩa là "đi lên". Từ bên trái sang, sợi dây đi xuống trước đã. Thế thì các đường cong võng xuống giống nhau ở điểm gì? Một con kiến bò trên dây từ trái sang phải, và Alice ghi hệ số góc của dây cung trên từng mét.

| Đoạn | 0 đến 1 | 1 đến 2 | 2 đến 3 | 0 đến 3 |
|---|---:|---:|---:|---:|
| Hệ số góc của dây cung | $-0{,}25$ | $0{,}25$ | $0{,}75$ | $0{,}25$ |

Lúc đầu xuống thoai thoải, rồi lên thoai thoải, rồi lên dốc hẳn. Độ dốc lớn dần, và không thể khác được. Ở mét thứ hai con kiến đang ở dưới gậy. Muốn đi từ móc trái đến đó, nó phải lên thoải hơn thanh gậy, trung bình là $0$. Muốn từ đó lên được móc phải, nó phải leo dốc hơn thanh gậy, tức $0{,}75$. Bản thân thanh gậy dốc $0{,}25$, nằm giữa hai số ấy. **Trên đường cong lồi, dây cung của đoạn sau không bao giờ kém dốc hơn dây cung của đoạn trước.** Độ dốc ở đây tính cả dấu, nên đi xuống là nhỏ hơn đi lên.

Lấy các đoạn ngắn dần lại thì dây cung trở thành tiếp tuyến, và đạo hàm cũng theo luật ấy: từ trái sang phải nó lớn lên, hoặc ít ra không giảm. Với sợi dây của chúng ta, $f'(x)=\frac12x-\frac12$, đi từ $-\frac12$ ở móc trái đến $1$ ở móc phải.

Chiều ngược lại cũng đúng. Giả sử ta chỉ biết rằng $f'$ không giảm. Lấy một cái kẹp nằm giữa hai cái kẹp khác. Theo định lý giá trị trung bình, dây cung bên trái có hệ số góc $f'(c)$ tại một chỗ $c$ ở bên trái cái kẹp giữa, còn dây cung bên phải có hệ số góc $f'(d)$ tại một chỗ $d$ ở bên phải. Vì $c<d$ nên dây cung bên trái không dốc hơn. Do đó cái kẹp giữa không nằm trên thanh gậy, và đường cong là lồi.

Đạo hàm $f'$ có lớn dần hay không, câu ấy ta biết cách trả lời rồi. Nó tăng hoặc giữ nguyên khi và chỉ khi độ dốc của chính nó, tức $f''$, không chỗ nào dưới $0$. Thành ra **khi có đạo hàm cấp hai, lồi nghĩa là $f''\ge0$ ở khắp nơi, còn lõm nghĩa là $f''\le0$ ở khắp nơi.** Một dòng tính thay được cho bao nhiêu là kẹp.

| Hàm số | $f''$ | Đường cong |
|---|---|---|
| $x^2$ và $x^4$ | $2$ và $12x^2$, không bao giờ âm | lồi |
| $\frac1x$ với $x>0$ | $\frac2{x^3}$, dương | lồi, tuy đi xuống |
| $\sqrt x$ với $x>0$ | $-\frac14x^{-3/2}$, âm | lõm, tuy đi lên |
| $x^3$ | $6x$, đổi dấu tại $0$ | bên trái lõm, bên phải lồi |
| $\lvert x\rvert$ | không có tại $0$ | vẫn lồi |

![Hình 3. Lồi, lõm, và lõm rồi lồi. Dây cung đứt nét nằm trên đường cong, nằm dưới, hoặc đổi bên.](figs/03-vi.svg)

Hàng cuối cho thấy vì sao định nghĩa lại nói về dây cung. Hai thanh gậy gặp nhau ở một chỗ gãy góc vẫn là lồi, dù tại đó không có độ dốc.

## Cán chổi chống từ dưới

Để cứu cái quần, Oliver lấy cán chổi đẩy sợi dây lên từ phía dưới. Tại chỗ chạm, cán chổi nằm dọc theo dây như một tiếp tuyến. Ở những chỗ khác, giữa hai bên có khoảng hở, và sợi dây ở phía trên. Đường cong lồi nằm phía trên mỗi tiếp tuyến của nó:

$$f(x)\ge f(c)+f'(c)\,(x-c).$$

Tại $c$ hai bên cùng xuất phát. Sang bên phải, đường cong không chỗ nào kém dốc hơn ở $c$, nên không tụt xuống dưới tiếp tuyến được. Sang bên trái, đường cong không chỗ nào dốc hơn ở $c$, nên lúc lùi về, nó không xuống nhanh hơn tiếp tuyến được. Tại $c=2$, tiếp tuyến có độ cao $1$ và hệ số góc $\frac12$. Đến móc phải nó cao $1{,}5$, còn sợi dây cao $1{,}75$.

Điều này có ích ở hai chỗ. Ai tính bằng tiếp tuyến thay cho một đường cong lồi thì biết mình sai về phía nào: kết quả không bao giờ quá lớn. Và chỗ nào tiếp tuyến nằm ngang thì cả đường cong ở phía trên nó. **Vậy trên đường cong lồi, chỗ nằm ngang là chỗ thấp nhất của cả đường, chứ không riêng quanh đó.** Với sợi dây này, chỗ ấy là $x=1$. Không cần so với chỗ nào khác nữa.

![Hình 4. Sợi dây với ba tiếp tuyến của nó. Dây nằm phía trên cả ba.](figs/04-vi.svg)

## Hai cái bánh và một con dốc

Làm lụng chán rồi thì có bánh. Có hai cái bánh vuông dày như nhau, một cái cạnh $20$ phân, một cái cạnh $40$ phân. Oliver đề nghị đổi cho công bằng: lấy hai cái đó, trả hai cái cạnh $30$ phân. Ba mươi là trung bình mà, cậu bảo, thì có khác gì đâu. Alice tính lại. Cái nhỏ và cái to cộng lại được $400+1600=2000$ xăng-ti-mét vuông. Hai cái cỡ vừa được $900+900=1800$. Cô giữ bánh của mình.

Đường cong $x^2$ là lồi, và tất cả bí mật nằm ở đó. Ở chính giữa $20$ và $40$, dây cung ở mức trung bình của các bình phương, là $1000$. Đường cong ở mức bình phương của trung bình, là $900$. Nó võng xuống dưới, như sợi dây phơi. Và số bánh không nhất thiết là hai. **Với hàm lồi, giá trị tại trung bình không vượt quá trung bình của các giá trị, dù lấy bao nhiêu chỗ.** Đó là **bất đẳng thức Jensen**.

Từ hai cái bánh sang ba cái thì làm thế nào? Lấy các cạnh $10$, $20$ và $60$, trung bình là $30$. Trước hết pha hai cái nhỏ: trung bình của chúng là $15$, và $15^2=225$ không vượt quá trung bình của $100$ và $400$, là $250$. Sau đó pha $15$ với $60$. Số $15$ thay mặt cho hai cái bánh nên được tính hai phần ba, số $60$ một phần ba, và $\frac23\cdot15+\frac13\cdot60=30$. Vậy

$$30^2=900\ \le\ \tfrac23\cdot225+\tfrac13\cdot3600=1350\ \le\ \tfrac23\cdot250+\tfrac13\cdot3600\approx1367.$$

Số cuối cùng chính là trung bình của ba bình phương. Có cái bánh thứ tư thì lại pha vào như cái thứ ba. Các phần chia cũng không cần bằng nhau, miễn là không phần nào âm và cộng lại được $1$.

Rồi phải mang cái quần đến nhà giặt, ba cây số leo dốc. Lúc lên Oliver đi hai cây số một giờ, lúc về sáu cây số một giờ. Trung bình là bốn, cậu bảo. Nhưng ba cây số đi với vận tốc hai thì mất một tiếng rưỡi, đi với vận tốc sáu thì mất nửa tiếng. Sáu cây số trong hai tiếng, vậy là ba cây số một giờ chứ đâu phải bốn. Với vận tốc $x$, số giờ để đi một cây số là $\frac1x$, mà $\frac1x$ là hàm lồi: tính trung bình cậu mất $\frac13$ giờ cho một cây số, còn nếu đi đều với vận tốc bốn thì chỉ mất $\frac14$.

![Hình 5. Bên trái là đường cong của những cái bánh: trung bình của các bình phương nằm trên bình phương của trung bình. Bên phải là đường cong của số giờ: trung bình của số giờ nằm trên số giờ ở vận tốc trung bình.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ cái quần ướt đến một quy tắc về trung bình.](figs/06-vi.svg)

Lần này Oliver phơi quần cách móc phải nửa mét. Chỗ ấy dây cao $1{,}31$ mét, dưới ống quần còn hở hai mươi mốt phân. Mèo Euclid đi kiểm tra. Mèo ta nằm xuống bên dưới, đúng chỗ nước nhỏ giọt, rồi lườm Oliver.

::: {.verse}
**Hai cái bánh**

| Một nhỏ với một to,
| Hay hai cái cỡ vừa?
| Nhỏ to gộp cả lại
| Nhiều bánh hơn. Đổi chưa?
|
| Lấy trung bình trước đã,
| Bình phương sau là thua.
| Đường cong nằm bên dưới,
| Bánh ấy tôi không mua.
:::

Biết hai đầu chưa phải là biết sợi dây chạy thế nào ở giữa. Oliver nhớ bài học này theo kiểu của cậu: biết hai điểm thì chưa đủ, chứ biết ba điểm chắc chắn là biết cả đường cong. Trên cửa tòa án có một tờ giấy sắp cho cậu thấy là không phải. Trên giấy in một công thức, phía trên là hai chữ to: TRUY NÃ. Phải hỏi một công thức những gì thì mới vẽ được chân dung của nó?

## Bí mật toán học

> **Hàm lồi.** Hàm số $f$ là lồi trên khoảng $I$ nếu $f\big(tx+(1-t)y\big)\le t\,f(x)+(1-t)\,f(y)$ với mọi $x$, $y$ thuộc $I$ và mọi $t$ thuộc $[0;1]$. Hàm số $f$ là lõm nếu $-f$ là lồi.
>
> **Ba dây cung.** Cho $f$ lồi, và gọi $s(x;y)$ là hệ số góc của dây cung từ $x$ đến $y$. Với $x<z<y$ ta có $s(x;z)\le s(x;y)\le s(z;y)$.
>
> **Dùng đạo hàm.** Cho $f$ khả vi trên khoảng mở $I$. Khi đó $f$ lồi khi và chỉ khi $f'$ tăng. Nếu $f$ khả vi hai lần thì $f$ lồi khi và chỉ khi $f''\ge0$ trên $I$.
>
> **Tiếp tuyến.** Nếu $f$ lồi và khả vi trên một khoảng mở thì $f(x)\ge f(c)+f'(c)(x-c)$ với mọi $x$ và $c$ trong khoảng ấy.
>
> **Bất đẳng thức Jensen.** Cho $f$ lồi trên $I$, các số $x_1,\dots,x_n$ thuộc $I$, và $t_1,\dots,t_n\ge0$ với $t_1+\dots+t_n=1$. Khi đó
>
> $$f(t_1x_1+\dots+t_nx_n)\le t_1f(x_1)+\dots+t_nf(x_n).$$

Các số $t$ là những phần chia. Khi mọi phần đều bằng $\frac1n$, ta được trung bình cộng quen thuộc. Chữ "tăng" ở đây cho phép $f'$ có lúc giữ nguyên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lồi: nằm dưới mỗi dây cung | Thanh gậy gác giữa hai cái kẹp | Biết đường cong ở phía nào của dây cung |
| Độ dốc không giảm | Con kiến bò trên dây | Kiểm tra bằng $f''\ge0$ |
| Nằm trên mỗi tiếp tuyến | Cán chổi chống từ dưới | Tính gần đúng và biết sai về phía nào |
| Nằm ngang là thấp nhất | Chỗ võng nhất của sợi dây | Tìm ngay giá trị nhỏ nhất |
| Bất đẳng thức Jensen | Hai cái bánh đổi hai cái bánh | Không nhầm hai loại trung bình |

## Thử nghĩ xem

1. Hàm số $x^4-x$ có lồi trên cả đường thẳng không?
2. Hàm số $x^3-3x$ lồi ở đâu, lõm ở đâu?
3. Chứng minh rằng $(a+b+c)^2\le3(a^2+b^2+c^2)$ với mọi số $a$, $b$, $c$.

::: {.answers}
**Lời giải.** 1. Có. Đạo hàm cấp hai là $12x^2$, không chỗ nào âm. 2. Đạo hàm cấp hai là $6x$. Vậy hàm số lõm khi $x\le0$ và lồi khi $x\ge0$. 3. Hàm số $x^2$ là lồi. Với ba phần chia đều bằng một phần ba, bất đẳng thức Jensen cho $\big(\frac{a+b+c}3\big)^2\le\frac{a^2+b^2+c^2}3$. Nhân hai vế với $9$.
:::

## Ghi chú lịch sử

**Đường cong không phải parabol.** Galileo cho rằng sợi dây xích treo hai đầu có hình parabol. Joachim Jungius chỉ ra rằng điều đó sai, và kết quả của ông được in năm 1669, khi ông đã mất. Đường cong đúng được tìm ra năm 1691, sau khi Jacob Bernoulli nêu bài toán làm lời thách đố. Leibniz, Huygens và Johann Bernoulli đều gửi lời giải. Huygens đã gọi nó là "catenary", lấy từ một chữ Latinh nghĩa là dây xích. Hai đường cong này dễ lẫn với nhau, vì cả hai đều nằm dưới mọi dây cung của mình.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Catenary", MacTutor, Famous Curves.*

**Bất đẳng thức từ công ty điện thoại.** Johan Jensen chưa bao giờ giữ một chức vụ ở trường đại học. Ông làm ở công ty điện thoại Copenhagen đến năm 1924, từ năm 1890 là trưởng phòng kỹ thuật, và làm toán lúc rảnh. Năm 1906 ông công bố bất đẳng thức về hàm lồi mà ngày nay mang tên ông. Nhiều bất đẳng thức trước đó người ta chứng minh riêng lẻ, hóa ra đều là trường hợp đặc biệt của nó. Bất đẳng thức về bình phương của trung bình, thứ Alice dùng để giữ bánh, thuộc loại đơn giản nhất trong số ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Johan Ludwig William Valdemar Jensen", MacTutor.*
