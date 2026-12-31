---
title: Dụng cụ tròn cho cái lỗ vuông
form: 2
quote: "Làm ơn xoay tôi sang chiều khác. Ơ không, thế này vẫn là chiều cũ."
by: "Cái nắp giếng, nói với bác thợ mộc"
---

Nắp giếng tròn không rơi được xuống giếng của mình, nắp vuông thì rơi. Hình vuông đo từ góc này sang góc kia dài hơn từ cạnh này sang cạnh kia, nên chỉ cần dựng nghiêng cái nắp rồi xoay đi một chút. Bác đào giếng biết điều ấy từ chính mình mà ra. Cái nắp vuông của bác hiện vẫn nằm dưới đó. Nắp tròn thì đo hướng nào bề ngang cũng bằng nhau, xoay kiểu gì cũng ở lại trên miệng.

Lần này bác đặt một cái tròn, bằng gỗ sồi, bán kính một mét. Bác thợ mộc lấy công theo diện tích và muốn biết con số ấy trước khi cưa. Cô bé Alice nhớ ở trường có dạy: $\pi$ mét vuông. "Thế ai đã đo?" bác thợ mộc hỏi. Alice chịu, vì cô chưa gặp ai từng đo cả.

Hai bạn cùng giáo sư Abel lấy một phần tư cái nắp ra xét. Đặt tâm ở $0$. Cách tâm $x$ về bên phải, vành nắp cao $\sqrt{1-x^2}$, theo định lý Pythagoras, vì bán kính bằng $1$. Vậy diện tích một phần tư nắp là

$$\int_0^1\sqrt{1-x^2}\,dx .$$

Ngăn trên cùng không có món nào hợp. Bên trong căn là $1-x^2$, mà bạn đi kèm $x$ thì vắng mặt. Đồ trong ngăn ấy lại toàn đồ thẳng, món nào cũng đòi đi từ trái sang phải bằng những bước đều nhau.

![Hình 1. Nắp vuông dựng nghiêng thì lọt qua chính cái lỗ của mình. Nắp tròn không lọt. Bên dưới là một phần tư cái nắp tròn.](figs/01-vi.svg)

## Đi vòng theo vành nắp

Bác đào giếng lấy ra một dụng cụ tròn: đoạn dây dài bằng bán kính, một đầu buộc vào cái đinh. Bác bảo đâu nhất thiết phải đi từ trái sang phải. Cứ men theo vành mà đi.

Ta bắt đầu ở điểm cao nhất rồi đi xuống dọc vành nắp. Gọi $t$ là quãng đường đã đi, tính bằng mét. Vì bán kính bằng $1$ nên $t$ cũng là số đo góc ở tâm. Đi được quãng $t$ thì ta đứng cách tâm $x=\sin t$ về bên phải, ở độ cao $\cos t$. Tới mút phải, sát mặt sàn, ta đã đi hết một phần tư vành. Cả vành dài $2\pi$, vì $\pi$ được định nghĩa như thế, nên một phần tư dài $\frac\pi2\approx1{,}57$.

| quãng $t$ dọc vành | $0$ | $0{,}4$ | $0{,}8$ | $1{,}2$ | $\frac\pi2$ |
|---|---:|---:|---:|---:|---:|
| khoảng cách $x=\sin t$ | 0 | 0,39 | 0,72 | 0,93 | 1 |
| độ cao $\cos t$ | 1 | 0,92 | 0,70 | 0,36 | 0 |

Có hai điều xảy ra. Thứ nhất, dấu căn biến mất. Thay $x$ bằng $\sin t$ thì dưới căn là $1-\sin^2t$, mà $\sin^2t+\cos^2t=1$ nên đó là $\cos^2t$. Căn của nó đúng bằng độ cao $\cos t$, như ta chờ đợi.

Thứ hai, các bước không còn đều nữa. Những bước bằng nhau trên vành cho dải rộng ở phía trên, chỗ vành gần như nằm ngang, và cho dải hẹp ở mé phải, chỗ vành đổ dốc. Tại $t=0{,}7$, bước $0{,}01$ trên vành chỉ đưa ta sang phải $0{,}0076$, vì $\cos0{,}7\approx0{,}765$. Nói chung, đạo hàm của $\sin t$ là $\cos t$, nên một bước ngắn $dt$ cho một dải rộng $dx=\cos t\,dt$. Bề rộng này phải tính vào hóa đơn:

$$\int_0^1\sqrt{1-x^2}\,dx=\int_0^{\pi/2}\cos t\cdot\cos t\,dt=\int_0^{\pi/2}\cos^2t\,dt .$$

Đây là phép đổi biến ở Chương 11 dùng theo chiều ngược lại. Ở đó ta tìm một phần bên trong đã có sẵn. Ở đây ta tự mang nó tới.

![Hình 2. Những bước đều nhau dọc vành cho các dải rộng hẹp khác nhau. Dải nào cũng cao cos t và rộng chừng cos t nhân với bước đi.](figs/02-vi.svg)

## Hai làn sóng trên một tấm ván

Hết căn thì lại đến bình phương. Diện tích dưới $\cos^2t$ là bao nhiêu?

Lấy một tấm ván dài $\frac\pi2$, cao $1$, rồi vẽ cả $\cos^2t$ lẫn $\sin^2t$ lên đó. Một làn sóng bắt đầu ở mép trên và hạ xuống mép dưới. Làn kia bắt đầu ở mép dưới và đi lên, và chính là làn thứ nhất soi trong gương. Vậy hai diện tích bằng nhau. Nhưng ở chỗ nào hai độ cao cộng lại cũng đúng bằng $1$, nên hai diện tích cộng lại là cả tấm ván. Mỗi làn được một nửa, tức là $\frac\pi4$.

![Hình 3. Hai làn sóng là ảnh của nhau trong gương, và cùng nhau lấp kín tấm ván. Mỗi làn chiếm một nửa diện tích.](figs/03-vi.svg)

Một phần tư nắp giếng như vậy có $\frac\pi4\approx0{,}785$ mét vuông, và cả cái nắp có $\pi$. Bác thợ mộc nhận đủ tiền công. Nếu bán kính là $r$ thì bề ngang nào, độ cao nào cũng gấp $r$ lần, nên diện tích là $\pi r^2$. Con số ấy suy ra từ độ dài của vành, và bây giờ thì đã có người đo.

Cách soi gương chỉ dùng được khi đi trọn từ $0$ đến $\frac\pi2$. Nếu có ai cưa cái nắp ở chỗ khác, ta cần một dụng cụ cho mọi $t$. Lấy $\cos2t=\cos^2t-\sin^2t$ cộng với $1=\cos^2t+\sin^2t$, ta được

$$\cos^2t=\frac{1+\cos2t}2 .$$

Vế phải không còn bình phương, và ngăn kéo mở được: $\frac t2+\frac{\sin2t}4$. Phần nắp từ $x=0$ đến $x=\frac12$ dừng ở góc $\frac\pi6$, có diện tích $\frac\pi{12}+\frac{\sqrt3}8\approx0{,}478$.

::: {.verse}
**Cái nắp**

| Nắp vuông nghiêng một góc thôi
| Là chui tuốt xuống, hỡi ơi, còn gì.
| Nắp tròn xoay hướng nào đi,
| Bề ngang vẫn thế, có khi nào chìm.
| Gặp căn, khỏi lục, khỏi tìm,
| Men theo vành nắp, lim dim một vòng.
| Hai bình phương cộng vừa xong
| Đúng bằng số một, căn không còn gì.
:::

## Oliver đi quá mút

Cậu Oliver muốn tự mình đi thử một vòng. Cậu đặt cái nắp xuống cỏ, bắt đầu từ đỉnh rồi men theo mép, mải đếm bước đến nỗi đi hết một phần tư mà không hay. Cậu đi tới tận $t=\pi$, tức là nửa vòng. Rồi cậu tính $\int_0^\pi\cos^2t\,dt=\frac\pi2$ và báo diện tích là $1{,}57$.

Nhưng cậu xuất phát ở đâu, và đang đứng ở đâu? Cả hai lần đều ở $x=0$. Tích phân từ $0$ đến $0$ thì bằng $0$. Cậu vừa tính công cho một chuyến đi không tới đâu cả.

Lỗi nằm ở dấu căn. Căn bậc hai không bao giờ âm. Qua khỏi mút phải thì $\cos t$ âm, vì vành nắp ở đó nằm dưới đường ngang giữa, và khi ấy căn của $\cos^2t$ không phải là $\cos t$ mà là độ lớn bỏ dấu của nó, $|\cos t|$. Vậy độ cao là $|\cos t|$. Còn bề rộng của một bước là $\cos t\,dt$, và bề rộng ấy âm, vì ta đang đi ngược về bên trái. Phần tư thứ hai bị trừ đi, $\frac\pi4-\frac\pi4=0$, thế là ổn. Ai muốn viết $\cos t$ thay cho dấu căn thì phải ở trong đoạn từ $-\frac\pi2$ đến $\frac\pi2$.

![Hình 4. Qua mút phải là đi ngược về bên trái. Các dải ở đoạn này bị trừ đi.](figs/04-vi.svg)

## Ba biểu thức, ba tam giác

Dụng cụ tròn dùng được vì $1-x^2$ thuộc về một tam giác: cạnh huyền bằng $1$, một cạnh góc vuông bằng $x$, và định lý Pythagoras cho cạnh còn lại. Với $1+x^2$ ta vẽ tam giác khác. Ở đó $1$ và $x$ là hai cạnh góc vuông, như cái thang có chân cách tường $1$ mét và chạm tường ở độ cao $x$ mét. Gọi $t$ là góc ở chân thang thì $x$ là $\tan t$.

| Trên phiếu có | Trong tam giác | Đặt | Khi đó |
|---|---|---|---|
| $1-x^2$ | $1$ là cạnh huyền | $x=\sin t$ | $1-x^2=\cos^2t$ |
| $1+x^2$ | $1$ và $x$ là hai cạnh góc vuông | $x=\tan t$ | $1+x^2=\frac1{\cos^2t}$ |
| $x^2-1$ | $x$ là cạnh huyền | $x=\cosh t$ | $x^2-1=\sinh^2t$ |

Thử dòng thứ hai với $\frac1{(1+x^2)^2}$ từ $0$ đến $1$. Đạo hàm của $\tan t$ là $\frac1{\cos^2t}$, nên $dx=\frac{dt}{\cos^2t}$, còn $\cos^4t$ thì nhảy lên tử. Rút gọn lại còn $\cos^2t$, từ góc $0$ đến góc $\frac\pi4$. Lại là làn sóng quen: $\frac\pi8+\frac14\approx0{,}643$. Ở dòng thứ ba cũng có thể dùng một góc, nhưng có hai hàm khác vừa khít mà không sinh ra phân số: $\cosh t$ là nửa tổng của $e^t$ và $e^{-t}$, còn $\sinh t$ là nửa hiệu. Với chúng, $\cosh^2t-\sinh^2t=1$.

![Hình 5. Ba tam giác vuông. Định lý Pythagoras cho biết cạnh nào là dấu căn.](figs/05-vi.svg)

## Số mũ lẻ, và một bài toán quay về

Đổi biến xong, trong tay ta là các lũy thừa của sin và cosin. Nếu có một số mũ lẻ thì có đường tắt. Trong $\sin^2t\,\cos^3t$, ta cho mượn một thừa số $\cos t$ làm bạn đi kèm của $\sin t$. Phần ở lại là $\cos^2t=1-\sin^2t$, và với $u=\sin t$ thì chỉ còn một đa thức:

$$\int_0^{\pi/2}\sin^2t\,\cos^3t\,dt=\int_0^1u^2(1-u^2)\,du=\frac13-\frac15=\frac2{15}.$$

Số mũ chẵn thì không làm thế được, vì cho mượn xong sẽ còn lẻ ra một $\cos t$. Khi ấy ta dùng công thức có $2t$.

Tờ phiếu cuối cùng là của một cái bơm: $e^x\sin x$, từ $0$ đến $\pi$, cần bơm lên xuống trong khi lực đẩy cứ tăng. Ở đây ta lấy tích phân từng phần, tức là dùng quy tắc đạo hàm của tích theo chiều ngược. Gọi tích phân ấy là $I$. Lượt đầu, với $e^x$ là phần đem lấy nguyên hàm, cho ra $-\int_0^\pi e^x\cos x\,dx$, vì ở hai mút $\sin x$ đều bằng $0$. Lượt sau cho ra $e^\pi+1-I$. Lại gặp $I$! Oliver tưởng thế là công cốc. Nhưng $I$ quay về mang theo dấu trừ:

$$I=e^\pi+1-I,\qquad\text{nên}\qquad I=\frac{e^\pi+1}2\approx12{,}07 .$$

Giả sử $I$ về với dấu cộng thì ta chỉ được $0=0$, và phải bắt đầu lại bằng cách khác.

## Con đường đã đi

![Hình 6. Nhìn tờ phiếu rồi chọn đường. Hai đường đầu dẫn đến các làn sóng, và làn sóng lại có hai lối riêng.](figs/06-vi.svg)

::: {.verse}
**Bài toán quay về**

| Gửi bài toán nọ đi xa,
| Từng phần hai lượt, về nhà vẫn y.
| Tưởng là công cốc chuyến đi,
| Nào ngờ mang dấu khác khi khởi hành.
| Chuyển sang vế nọ cho nhanh,
| Gom hai phần giống, hóa thành gấp đôi.
:::

Cái nắp mới đã nằm trên miệng giếng, và chẳng ai xoay được cách nào cho rơi xuống. Bác đào giếng ngồi lên đó mà ăn cơm. Đúng lúc ấy giáo sư mở ra bản hợp đồng của hai làng gửi đến, và bác quên cả cái thìa đang cầm. Hai làng muốn một cái giếng không có đáy. Trên giấy ghi giá của từng mét, và bên dưới là câu hỏi: đào mãi không dừng thì tất cả hết bao nhiêu tiền?

## Bí mật toán học

> **Đổi biến lượng giác.** Trong phạm vi ghi trong ngoặc, dấu căn trở thành một hàm mà không phải lo về dấu:
>
> - $\sqrt{1-x^2}$: đặt $x=\sin t$ ($-\frac\pi2\le t\le\frac\pi2$). Khi đó $\sqrt{1-x^2}=\cos t$ và $dx=\cos t\,dt$.
> - $1+x^2$: đặt $x=\tan t$ ($-\frac\pi2<t<\frac\pi2$). Khi đó $1+x^2=\frac1{\cos^2t}$ và $dx=\frac{dt}{\cos^2t}$.
> - $\sqrt{x^2-1}$ với $x\ge1$: đặt $x=\cosh t$ ($t\ge0$). Khi đó $\sqrt{x^2-1}=\sinh t$ và $dx=\sinh t\,dt$.
>
> **Lũy thừa của sin và cosin.** Nếu có một số mũ lẻ, dùng một thừa số làm bạn đi kèm rồi đổi phần còn lại bằng $\sin^2t+\cos^2t=1$. Nếu cả hai số mũ đều chẵn, dùng công thức hạ bậc
>
> $$\cos^2t=\frac{1+\cos2t}2,\qquad\sin^2t=\frac{1-\cos2t}2 .$$
>
> **Hình tròn** bán kính $r$ có diện tích $\pi r^2$.

Nếu thay cho $1$ là $a^2$ với $a>0$ thì đặt $x=a\sin t$, và tương tự với hai trường hợp kia. Góc $t$ được đo bằng độ dài cung trên đường tròn bán kính $1$, tức là theo radian. Đổi biến thì phải đổi cả cận: từ $x=0$ và $x=1$ thành $t=0$ và $t=\frac\pi2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $x=\sin t$ | Đi dọc vành nắp giếng | Làm mất căn của $1-x^2$ |
| $\cos^2t$ và $\sin^2t$ | Hai làn sóng chung một tấm ván | Mỗi làn cao trung bình $\frac12$ |
| Độ lớn của $\cos t$ | Oliver đi quá mút | Ở lại nơi mà dấu còn đúng |
| $x=\tan t$ | Cái thang dựa tường | Khi mẫu có $1+x^2$ |
| Số mũ lẻ | Cho mượn một thừa số | Đổi sin và cosin thành đa thức |
| Từng phần hai lượt | Bài toán quay về với dấu trừ | $e^x\sin x$ và $e^x\cos x$ |

## Thử nghĩ xem

1. Tính $\int_0^\pi\sin^3t\,dt$. Bạn cho mượn thừa số nào?
2. Một cái nắp hình bầu dục có vành trên là $y=3\sqrt{1-\frac{x^2}4}$, với $x$ từ $-2$ đến $2$, vành dưới cũng vậy. Diện tích nắp là bao nhiêu?
3. Công thức $\sin2t\,\sin3t=\frac{\cos t-\cos5t}2$ suy ra từ công thức của $\cos(3t-2t)$ và $\cos(3t+2t)$. Vậy $\int_0^\pi\sin2t\,\sin3t\,dt$ bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Cho mượn một $\sin t$, là bạn đi kèm của $\cos t$ nếu không kể dấu. Với $u=\cos t$ ta được $\int_{-1}^1(1-u^2)\,du=2-\frac23=\frac43$. 2. Đặt $x=2\sin t$. Độ cao được nhân với $3$, bề ngang được nhân với $2$, nên diện tích là $6\pi$, và nói chung là $\pi ab$. 3. Bằng $0$, vì $\sin t$ và $\sin5t$ đều bằng $0$ ở hai mút. Hai làn sóng có số lần dao động nguyên khác nhau thì triệt tiêu nhau như thế. Cả Chương 17 dựa vào điều này.
:::

## Ghi chú lịch sử

**Người đi vào giữa các con số.** John Wallis muốn tính diện tích dưới $\sqrt{1-x^2}$, tức một phần tư hình tròn, mà chưa có phép đổi biến nào. Trong cuốn sách năm 1656, ông tính được với $(1-x^2)^n$ khi $n$ là số nguyên. Dấu căn ứng với $n=\frac12$, nằm giữa $0$ và $1$. Thế là ông nhìn quy luật ở các số nguyên mà đoán xem ở giữa phải là gì. Ông gọi cách ấy là nội suy, một từ do chính ông đưa vào toán học. Kết quả là $\frac\pi2$ dưới dạng một tích vô hạn, $\frac{2\cdot2\cdot4\cdot4\cdot6\cdot6\cdots}{1\cdot3\cdot3\cdot5\cdot5\cdot7\cdots}$. Huygens không chịu tin, cho đến khi được thấy tích ấy cho những giá trị gần đúng. Với $x=\sin t$, muốn có diện tích này chỉ cần hai làn sóng và một tấm gương.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Wallis", MacTutor.*
