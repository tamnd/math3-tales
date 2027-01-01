---
title: Cây sào vuông góc với vải
form: 2
quote: "Hội đặt một con nhím. Cho tới nay hội mới nhận được một cái bàn chải."
by: "Thư của Hội những người yêu nhím"
---

Đơn đặt hàng của Hội những người yêu nhím rất ngắn: một chiếc lều tròn có gai để làm thân, và một cái nón nhọn bên cạnh để làm mũi. Cuối thư có câu: "Gai phải vuông góc với da. Chúng tôi sẽ kiểm tra."

Sáng thứ ba, Oliver đem chiếc lều tròn hôm thứ hai ra, cùng với một bó sào mảnh sơn xanh lá. Cậu cắm từng cây xuyên qua vải, cây nào cũng thẳng đứng, vì đã là sào thì phải đứng cho thẳng. Rồi bà chủ tịch hội đi qua đồng cỏ tới. Bà đi quanh lều một vòng, bảo ở nhà bà cũng có một cái giống hệt. Bà dùng để chải đầu.

![Hình 1. Mỗi chiếc lều có bảy cái gai. Bên trái, cái nào cũng dựng đứng. Bên phải, mỗi cái vuông góc với vải ở đúng chỗ của mình.](figs/01-vi.svg)

Chỉ có cái gai trên đỉnh lều là đúng. Ở mọi chỗ khác vải nằm nghiêng, nên gai cũng phải ngả. Nhưng ngả bao nhiêu, và ngả về phía nào? Bà Nell cũng muốn biết. Bà có một cây sào định chống vào vải từ bên trong, và hễ đứng lệch là sào trượt.

## Hỏi cả hai sợi chỉ

Mọi người bắt đầu từ miếng vá, ở chỗ $(2;2;0{,}5)$. Hai sợi chỉ màu gặp nhau tại đó, và từ hôm thứ hai ta đã biết vận tốc trên từng sợi: $(1;0;-2)$ trên sợi cam và $(0;1;-2)$ trên sợi xanh dương. "Vuông góc với vải" nghĩa là gì thì còn phải bàn, nhưng ít nhất cây sào phải vuông góc với hai mũi tên này.

Hai mũi tên vuông góc với nhau nếu nhân từng cặp số tương ứng rồi cộng lại thì được $0$; đó là phép thử ở Chương 1. Cây sào thẳng đứng của Oliver là $(0;0;1)$, và nhân với sợi cam thì được $1\cdot0+0\cdot0+(-2)\cdot1=-2$. Vậy là hỏng. Cậu thử cây khác.

| Cây sào | Với $(1;0;-2)$ | Với $(0;1;-2)$ | Vuông góc với cả hai? |
|---|---:|---:|---|
| $(0;0;1)$, thẳng đứng | $-2$ | $-2$ | không |
| $(1;1;0)$, nằm ngang, hướng ra xa cột | $1$ | $1$ | không |
| $(2;2;1)$ | $0$ | $0$ | có |
| $(-2;-2;-1)$ | $0$ | $0$ | có, chống từ bên trong |

Dòng thứ ba không cần ai đoán. Gọi cây sào là $(p;q;r)$. Sợi cam đòi $p-2r=0$, sợi xanh dương đòi $q-2r=0$. Vậy $p$ và $q$ đều gấp đôi $r$, chỉ còn độ dài là tùy ý: mọi lời giải đều là bội của $(2;2;1)$. Tất cả nằm trên một đường thẳng, một phía đi ra khỏi lều, phía kia đi vào trong. Oliver cần nửa ngoài, bà Nell cần nửa trong.

![Hình 2. Cây sào xanh lá ở miếng vá. Bên phải là sợi cam nhìn từ bên cạnh: cây sào xám thẳng đứng nhưng không vuông góc, cây xanh lá thì tạo với sợi chỉ một góc vuông. Trên chiếc lều, các mũi tên được vẽ ngắn đi một nửa.](figs/02-vi.svg)

Hai sợi chỉ thế là ưng rồi. Còn con bọ rùa bò chéo qua miếng vá thì sao? Hôm thứ hai ta đã thấy vận tốc của nó là $a\,\mathbf r_u+b\,\mathbf r_v$. Nhân với cây sào thì mỗi phần cho $0$, nên tổng là $a\cdot0+b\cdot0=0$. Chẳng hạn $(1;-1;0)$ với $(2;2;1)$ cho $2-2+0=0$. Vậy cây sào nào vuông góc với hai sợi chỉ thì vuông góc với mọi lối đi trên vải qua chỗ ấy. Cây sào như thế gọi là một **vector pháp tuyến** của mặt. Trên đồng cỏ ai cũng gọi là "cây sào", và trong chương này cây sào luôn là một mũi tên như thế, vuông góc với vải. Còn thứ chống ở giữa lều là cái cột.

::: {.verse}
**Cái gai**

| Cái gai hỏi sợi chỉ xanh,
| Xanh rằng: "Vuông góc với anh đấy mà."
| Sợi cam lắc: "Lệch còn xa!"
| Nghiêng thêm chút nữa thế là đẹp đôi.
| Hai bên cùng gật đầu rồi,
| Bao nhiêu lối khác khỏi ngồi hỏi thêm.
:::

## Một cây sào nói hai điều

Chiếc lều cần một trăm cái gai, và cứ mỗi cái Oliver lại phải giải hai phương trình. Lúc ấy Alice ngồi trên cỏ và đã vẽ xong cây sào ở ba chỗ. Cô còn vẽ cả tấm ván nhỏ nhận được khi lấy hai mũi tên $\mathbf r_u$ và $\mathbf r_v$ làm hai cạnh, một hình bình hành. Bội nào của cây sào cũng vuông góc với vải, nên cô phải chọn một cây, và cô lấy cây có số cuối là $1$.

![Hình 3. Ở ba chỗ, mỗi chỗ một tấm ván áp vào lều. Hai cạnh của ván là hai mũi tên đen, và cây sào đứng ở chỗ hai mũi tên bắt đầu. Mọi thứ được vẽ ngắn đi một nửa.](figs/03-vi.svg)

| Chỗ | Hai mũi tên | Cây sào có số cuối là $1$ | Độ dài cây sào | Diện tích tấm ván |
|---|---|---|---:|---:|
| $(0;0)$ | $(1;0;0)$, $(0;1;0)$ | $(0;0;1)$ | $1$ | $1$ |
| $(1;2)$ | $(1;0;-1)$, $(0;1;-2)$ | $(1;2;1)$ | $\sqrt6\approx2{,}45$ | $\sqrt6\approx2{,}45$ |
| $(2;2)$ | $(1;0;-2)$, $(0;1;-2)$ | $(2;2;1)$ | $3$ | $3$ |

Hai cột cuối giống hệt nhau. Chuyện này đáng xem lại, vì có ai hỏi cây sào về diện tích đâu. Hãy lấy tấm ván ở miếng vá. Mỗi cạnh của ván dài $\sqrt{1+4}=\sqrt5$. Bóng của cạnh này trên cạnh kia bằng tích vô hướng chia cho độ dài ấy, tức là $\frac{4}{\sqrt5}$, cũng theo Chương 1. Định lý Pythagoras cho chiều cao của tấm ván ứng với cạnh ấy: bình phương của chiều cao là $5-\frac{16}5=\frac95$. Vậy bình phương của diện tích là $5\cdot\frac95=9$, và diện tích là $3$. Còn cây sào $(2;2;1)$ dài $\sqrt{4+4+1}=3$.

Alice chọn số cuối là $1$, có phải chỉ là may không? Hãy nhìn tấm ván từ ngay trên cao. Một cạnh đi về đông một mét, cạnh kia đi về bắc một mét, nên giữa trưa bóng của tấm ván trên mặt đất rộng đúng một mét vuông. Tấm ván nghiêng thì rộng hơn bóng của mình. Cây sào ngả đúng bằng góc nghiêng của tấm ván, nên sào cũng dài hơn phần thẳng đứng của mình bấy nhiêu lần. Bóng là $1$, phần thẳng đứng cũng là $1$, vì thế độ dài cây sào chính là diện tích tấm ván. Chọn số cuối là $2$ thì sai ngay.

![Hình 4. Ba tấm ván đặt nằm phẳng, mỗi tấm ghi diện tích, bên dưới là cây sào ghi độ dài. Đường đứt nét là chiều cao.](figs/04-vi.svg)

Vậy hướng của cây sào này cho biết mảnh vải nhỏ nghiêng thế nào, còn độ dài cho biết mảnh vải ấy rộng bao nhiêu. Trên đỉnh lều vải nằm ngang, một mét vuông cỏ đội trên đầu chừng một mét vuông vải. Chỗ càng dốc thì sào càng dài, và mảnh vải phía trên cùng một khoảnh đất càng rộng.

Có một công thức tìm ra đúng cây sào này từ hai mũi tên bất kỳ $\mathbf a=(a_1;a_2;a_3)$ và $\mathbf b=(b_1;b_2;b_3)$. Đó là **tích có hướng**, viết bằng một dấu chéo:

$$\mathbf a\times\mathbf b=(a_2b_3-a_3b_2;\ a_3b_1-a_1b_3;\ a_1b_2-a_2b_1).$$

Muốn tính số thứ nhất thì bỏ qua các số thứ nhất rồi nhân chéo những số còn lại, hai số kia cũng làm như vậy. Nhưng phải đúng thứ tự. Hãy đi vòng $1,2,3$ rồi về $1,2$: số thứ nhất bắt đầu từ $a_2b_3$, số thứ hai từ $a_3b_1$, số thứ ba từ $a_1b_2$. Ai tính số thứ hai mà bắt đầu từ $a_1b_3$ thì sai dấu. Ở miếng vá ta được

$$\bigl(0\cdot(-2)-(-2)\cdot1;\ (-2)\cdot0-1\cdot(-2);\ 1\cdot1-0\cdot0\bigr)=(2;2;1).$$

Vì sao kết quả lúc nào cũng vuông góc với $\mathbf a$? Nhân lần lượt với $a_1$, $a_2$, $a_3$ rồi cộng lại. Sáu tích hiện ra và khử nhau từng đôi: $a_1a_2b_3$ đến từ số thứ nhất, $-a_2a_1b_3$ đến từ số thứ hai, và bốn tích kia cũng vậy. Với $\mathbf b$ cũng thế. Còn độ dài thì luôn bằng diện tích hình bình hành: khai triển bình phương của độ dài, ta được $(\mathbf a\cdot\mathbf a)(\mathbf b\cdot\mathbf b)-(\mathbf a\cdot\mathbf b)^2$, và đó chính là phép tính bằng bóng mà ta vừa làm, $5\cdot5-4^2=9$.

Nếu đổi thứ tự hai mũi tên thì mọi dấu đều đảo, và cây sào chỉ sang phía kia. Với mái lều cho bởi độ cao thì công thức chỉ cần tính một lần là dùng mãi. Mái có độ cao $f$ thì hai mũi tên là $(1;0;f_x)$ và $(0;1;f_y)$, và cây sào là

$$(-f_x;\ -f_y;\ 1).$$

Trên chiếc lều tròn, hai độ dốc là $-u$ và $-v$, nên cây sào ở $(u;v)$ là $(u;v;1)$. Chưa tới bữa trưa Oliver đã có đủ một trăm cái gai.

## Tấm ván ở miếng vá

Giờ ta có thể đóng vào cái gai ở miếng vá một tấm ván vuông góc với gai, sao cho ván chạm vào vải. Một chỗ $(x;y;z)$ nằm trên ván nếu đoạn đường từ miếng vá tới chỗ ấy vuông góc với cây sào:

$$2(x-2)+2(y-2)+(z-0{,}5)=0.$$

Đó là mặt phẳng tiếp xúc, ta đã gặp ở Chương 4 khi nói về độ cao của quả đồi. Ván áp vào vải sát tới đâu? Hãy đi về đông dọc theo sợi cam. Sau một bước dài $h$ tính trên mặt đất, tấm ván ở độ cao $0{,}5-2h$, còn vải ở độ cao $0{,}5-2h-\frac12h^2$.

| Bước $h$ | Tấm ván | Vải | Khe hở $\frac12h^2$ | Khe hở chia cho bước |
|---:|---:|---:|---:|---:|
| $1$ | $-1{,}5$ | $-2$ | $0{,}5$ | $0{,}5$ |
| $0{,}1$ | $0{,}3$ | $0{,}295$ | $0{,}005$ | $0{,}05$ |
| $0{,}01$ | $0{,}48$ | $0{,}47995$ | $0{,}00005$ | $0{,}005$ |

Ở dòng đầu, ta cứ dùng tiếp quy tắc ra ngoài mép lều, xuống cả dưới mặt đất. Cái đáng xem là cột cuối: khe hở nhỏ đi, và nhỏ cả khi đem so với bước đi. Đi hướng khác cũng thế, vì bước $h$ về đông và $k$ về bắc thì khe hở là $\frac12(h^2+k^2)$. Khi nói một mảnh lều nhỏ gần như phẳng, ta muốn nói đúng điều ấy.

![Hình 5. Sợi cam và tấm ván nhìn từ bên cạnh. Bước ngắn đi một nửa thì khe hở chỉ còn một phần tư.](figs/05-vi.svg)

## Cái mũi

Trên chiếc lều quả bóng của các em bé, hai mũi tên là

$$\begin{aligned}\mathbf r_\varphi&=(2\cos\varphi\cos\theta;\ 2\cos\varphi\sin\theta;\ -2\sin\varphi),\\ \mathbf r_\theta&=(-2\sin\varphi\sin\theta;\ 2\sin\varphi\cos\theta;\ 0).\end{aligned}$$

Số thứ ba của tích có hướng là $4\cos\varphi\sin\varphi\,(\cos^2\theta+\sin^2\theta)=2\sin\varphi\cdot2\cos\varphi$, mà $2\cos\varphi$ là độ cao của chỗ đang xét, tính từ tâm quả bóng. Hai số kia tính ra cũng vậy. Tóm lại, cây sào bằng $2\sin\varphi$ nhân với mũi tên từ tâm quả bóng tới chỗ đang xét. Vậy gai nào cũng chỉ thẳng ra xa tâm, như vỏ hạt dẻ gai. Riêng ở đỉnh, nơi $\varphi=0$, và ở đáy, nơi $\varphi=180°$, công thức cho $(0;0;0)$, mà mũi tên ấy thì không chỉ hướng nào cả. Có phải bỏ trống cái gai trên đỉnh không?

Không, vẫn có một cái gai vừa khớp. Ở đỉnh, mười hai chiếc khuy hôm thứ hai chồng lên một điểm, một trong hai sợi chỉ đứng yên tại đó, và sợi chỉ đứng yên thì không trả lời được. Nhưng nhìn là thấy vải ở chỗ ấy nằm ngang, nên cây sào thẳng đứng vừa khớp. Trên tấm vải phẳng cũng có thể xảy ra chuyện này, nếu bà Nell dồn các sợi chỉ vào giữa sao cho địa chỉ $(u;v)$ đi tới $(u^3;v;0)$. Mũi tên $\mathbf r_u=(3u^2;0;0)$ bằng 0 khi $u=0$, và ở đó công thức chẳng nói được gì, dù vải phẳng như mặt bàn.

Cuối cùng là cái nón làm mũi nhím. Oliver cầm một cái gai trèo lên đỉnh nón và không biết phải đặt gai thế nào. Từ đó có bốn lối đi xuống, về đông, tây, bắc và nam, với các vận tốc $(1;0;-1)$, $(-1;0;-1)$, $(0;1;-1)$, $(0;-1;-1)$. Với cây sào $(p;q;r)$, hai lối đầu đòi $p-r=0$ và $-p-r=0$. Cộng lại thì $r=0$, rồi $p=0$. Hai lối sau cho $q=0$. Vậy chẳng còn cây sào nào, dù có vẽ sợi chỉ kiểu gì đi nữa.

Khi công thức cho $(0;0;0)$, đó cũng là cách phân biệt hai trường hợp: ta hỏi các lối đi trên vải. Ở đỉnh quả bóng, lối nào lúc xuất phát cũng nằm ngang, và một cây sào hợp với tất cả. Ở đỉnh nón thì không có cây nào như thế.

![Hình 6. Trên quả bóng, chỗ nào cũng có một cái gai đúng, kể cả ở đỉnh. Từ đỉnh nón có bốn lối đi xuống, hai lối ở phía sau, và không cây sào nào vuông góc với cả bốn.](figs/06-vi.svg)

Cậu đành thú thật với bà chủ tịch. Bà ngước nhìn cái chóp trơ trụi, và lần đầu tiên trong ngày bà thấy hài lòng. "Dĩ nhiên rồi," bà nói. "Có con nhím nào mọc gai trên mũi đâu."

## Con đường đã đi

![Hình 7. Từ cái bàn chải tới cái mũi.](figs/07-vi.svg)

Trong lều, cây sào của bà Nell giờ đứng ở miếng vá theo hướng $(-2;-2;-1)$ và không trượt nữa, vì lực đẩy của sào không có phần nào chạy dọc theo vải. Trước khi về, bà ghi ba độ dài $1$; $2{,}45$ và $3$ vào sổ mẫu, cạnh tên ba chỗ. Thứ tư, người bán vải sẽ mang hóa đơn tới. Đã biết từng mảnh nhỏ rộng bao nhiêu, liệu có nói được cả chiếc lều hết bao nhiêu vải không?

## Bí mật toán học

> **Tích có hướng** của $\mathbf a,\mathbf b\in\mathbb R^3$: $\ \mathbf a\times\mathbf b=(a_2b_3-a_3b_2;\ a_3b_1-a_1b_3;\ a_1b_2-a_2b_1)$. Vector này vuông góc với $\mathbf a$ và $\mathbf b$, độ dài bằng diện tích hình bình hành có hai cạnh $\mathbf a$ và $\mathbf b$, và $\mathbf b\times\mathbf a=-\mathbf a\times\mathbf b$. Tích bằng $\mathbf 0$ khi và chỉ khi một trong hai mũi tên là bội của mũi tên kia.
>
> **Vector pháp tuyến** của mặt $\mathbf r$ với các sợi chỉ này: $\ \mathbf N=\mathbf r_u\times\mathbf r_v$. Nếu $\mathbf N\ne\mathbf 0$ thì $\mathbf N$ vuông góc với vận tốc của mọi đường cong trơn nằm trên mặt và đi qua điểm ấy.
>
> **Mặt phẳng tiếp xúc** tại $\mathbf p=\mathbf r(u_0;v_0)$, nếu ở đó $\mathbf N\ne\mathbf 0$: mọi $\mathbf x$ thỏa mãn $\mathbf N\cdot(\mathbf x-\mathbf p)=0$.
>
> **Đồ thị** của $f$: $\ \mathbf N=(-f_x;-f_y;1)$, không bao giờ bằng $\mathbf 0$.
>
> **Mặt cầu** bán kính $a$, với hai tham số $\varphi,\theta$: $\ \mathbf N=a\sin\varphi\;\mathbf r$, có độ dài $a^2\sin\varphi$.

Hãy đọc $\mathbf N\cdot(\mathbf x-\mathbf p)=0$ là "đoạn đường từ $\mathbf p$ tới $\mathbf x$ vuông góc với cây sào". Muốn biết $\mathbf a\times\mathbf b$ chỉ sang phía nào thì dùng bàn tay phải: các ngón khum từ $\mathbf a$ sang $\mathbf b$, ngón cái chỉ hướng của tích. Quy tắc cuối này ta tạm tin, nhưng có thể thử với $(1;0;0)$ và $(0;1;0)$, vì công thức cho $(0;0;1)$. Một mặt gọi là **chính quy** nếu bên trong mép của $D$ luôn có $\mathbf N\ne\mathbf 0$ và không chỗ nào có hai địa chỉ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Vuông góc với hai sợi chỉ | Cái gai hỏi xanh rồi hỏi cam | Vuông góc với mọi lối đi trên vải |
| Tích có hướng | Công thức cho một trăm cái gai | Tìm cây sào mà không phải giải phương trình |
| Độ dài cây sào | Tấm ván đặt nằm phẳng | Biết một mảnh nhỏ rộng bao nhiêu |
| Mặt phẳng tiếp xúc | Tấm ván đóng vào cái gai | Thay vải cong bằng ván phẳng, gần một chỗ |
| $\mathbf N=\mathbf 0$ ở đỉnh quả bóng | Sợi chỉ đứng yên | Biết lỗi ở sợi chỉ |
| Không có sào ở đỉnh nón | Cái mũi của con nhím | Biết lỗi ở tấm vải |

## Thử nghĩ xem

1. Một mái lều có độ cao $u^2-v^2$. Cây sào đứng trên mái ở $(1;1)$ là cây nào, và dài bao nhiêu?
2. Cây sào của bức tường tròn $(2\cos\theta;\ 2\sin\theta;\ s)$ là gì? Sào chỉ vào trong phòng hay ra ngoài?
3. Vì sao cây sào $(-f_x;-f_y;1)$ của một mái lều không bao giờ ngắn hơn $1$? Điều ấy nói gì về vải và mặt đất?

::: {.answers}
**Lời giải.** 1. Hai độ dốc là $2u=2$ và $-2v=-2$, nên cây sào là $(-2;2;1)$. Độ dài là $\sqrt{4+4+1}=3$. 2. Hai mũi tên là $(-2\sin\theta;\ 2\cos\theta;\ 0)$ và $(0;0;1)$, và công thức cho $(2\cos\theta;\ 2\sin\theta;\ 0)$. Sào chỉ thẳng ra xa cột, tức là ra ngoài phòng. Đổi thứ tự hai sợi chỉ thì sào chỉ vào trong. 3. Độ dài là $\sqrt{f_x^2+f_y^2+1}$, và tổng các bình phương không lấy bớt gì của số $1$. Vậy một mảnh mái nhỏ ít nhất cũng rộng bằng khoảnh đất bên dưới, và chỉ rộng bằng nhau ở nơi mái nằm ngang.
:::

## Ghi chú lịch sử

**Cuốn sách mà tác giả không tự viết.** Josiah Willard Gibbs ở Yale lập ra một hệ thống công thức nhỏ gọn cho các mũi tên trong không gian. Năm 1881 và năm 1884, ông cho in những tập bài giảng để sinh viên của mình dùng. Ông lấy một số ý của Grassmann, và hệ thống này áp dụng vào vật lý dễ hơn nhiều so với hệ thống của Hamilton. Gibbs thử các công thức trên một sao chổi được nhìn thấy năm 1880. Chỉ từ ba lần quan sát, các công thức ấy đã cho ra đường bay của sao chổi, và phải tính ít hơn phương pháp của Gauss. Nhưng mãi tới năm 1901 mới có một cuốn sách đàng hoàng, do một học trò của ông là E. B. Wilson soạn theo bài giảng của thầy. Trong sách ấy, dấu chéo đứng giữa hai mũi tên, đúng như trong truyện.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Josiah Willard Gibbs", và "Earliest Uses of Symbols of Operation", MacTutor History of Mathematics.*
