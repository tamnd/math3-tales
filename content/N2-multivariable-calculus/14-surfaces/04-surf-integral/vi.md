---
title: Cánh buồm ướt
form: 2
quote: "Cháu có nếm đâu. Cháu chỉ đứng gần nồi, tay cầm thìa."
by: "Oliver, trong lều bếp"
---

Sáng thứ năm, bà bếp nghi Oliver ăn vụng súp.

Cái gì bà cũng cân. Tối hôm trước bà đã cân nồi súp, qua một đêm để lửa nhỏ, nồi nhẹ đi $290$ gam. Không có ai khác lại gần nồi, mà trong túi Oliver lại có một cái thìa. Cậu chỉ lên trên. Phía trên nồi có căng một cánh buồm nhỏ để chắn tàn lửa, và hơi nước đã bay hết vào đó. Mép dưới giờ đã khô lại, nhưng góc trên cùng thì ướt tới mức bóng loáng.

"Thế thì vắt ra đi," bà bếp bảo, "rồi cân chỗ nước ấy."

Nhưng bà Nell nói vải buồm không được vắt, vắt một lần là không bao giờ treo phẳng lại nữa. Vậy Oliver phải tìm xem có bao nhiêu nước trong một tấm vải chỗ ướt chỗ khô, mà chỉ được nhìn và sờ.

![Hình 1. Nồi súp hụt 290 gam. Nếu chỗ nước ấy nằm trong buồm thì Oliver vô tội.](figs/01-vi.svg)

## Ở đây ướt tới đâu?

Cánh buồm là một tam giác. Hai góc buộc vào hai cọc ngắn sát đất, tại $(1;0;0)$ và $(0;1;0)$, góc thứ ba buộc vào đầu một cây cột tại $(0;0;1)$, tất cả tính bằng mét. Alice cắt giấy thấm thành những ô vuông cạnh $10$ xăng-ti-mét rồi áp vào buồm ở các độ cao khác nhau. Trước và sau khi áp, cô đều đặt từng ô lên chiếc cân nhỏ của bà bếp.

| Độ cao $z$, mét | Nước trong một ô, gam | Nếu là cả một mét vuông |
|---:|---:|---:|
| $0$ | $0$ | $0$ kg |
| $1/4$ | $2{,}5$ | $0{,}25$ kg |
| $1/2$ | $5$ | $0{,}5$ kg |
| $3/4$ | $7{,}5$ | $0{,}75$ kg |

Một trăm ô như thế ghép thành một mét vuông, nhờ vậy mà có cột cuối. Thế là ở độ cao $z$, mỗi mét vuông vải giữ $z$ ki-lô-gam nước. Ta gọi số ấy là độ ướt. Chỗ nào trên buồm cũng có độ ướt, cũng như chỗ nào cũng có độ cao, nên độ ướt là một hàm số trên tấm vải.

![Hình 2. Cánh buồm trên ba điểm buộc. Càng sẫm là càng ướt. Dọc mỗi đường đứt, độ ướt bằng nhau.](figs/02-vi.svg)

Cánh buồm rộng bao nhiêu? Đó là tam giác có cả ba cạnh dài $\sqrt2$ mét, và tam giác như thế có diện tích $\frac{\sqrt3}2\approx0{,}866$ mét vuông.

Oliver tính xong ngay. Ở dưới cùng độ ướt là $0$, trên đỉnh là $1$, vậy trung bình là $\frac12$; nửa ki-lô-gam trên mỗi mét vuông, với $0{,}866$ mét vuông, thành $433$ gam. Bà bếp nhướng mày. Nồi súp đâu có hụt nhiều nước đến thế. Kiểu này chắc bà phải đếm lại cả thìa, kẻo mất.

## Bốn mảnh, mười sáu mảnh

Ta nhìn lại cánh buồm. Phía dưới, nơi gần như khô, buồm rất rộng. Phía trên, nơi ướt sũng, chỉ có một góc hẹp. Vậy chỗ thật ướt thì ít vải, chỗ hơi ẩm thì nhiều vải, và ai lấy số nằm giữa chỗ khô nhất với chỗ ướt nhất là đã quên mất mỗi chỗ có bao nhiêu vải.

Alice kẻ các đường nối trung điểm của các cạnh. Giờ cánh buồm gồm bốn tam giác bằng nhau, mỗi tam giác $0{,}2165$ mét vuông. Trong một tam giác nhỏ như thế độ ướt không thay đổi nhiều, và cô lấy độ ướt ở **trọng tâm**, tức là điểm gặp nhau của ba đường nối mỗi góc với trung điểm của cạnh đối diện. Ta coi như đã biết một điều: từ góc đi dọc đường nối ấy, trọng tâm nằm ở hai phần ba quãng đường. Trong mảnh trên cùng, một đường như thế đi từ độ cao $1$ xuống độ cao $\frac12$, và hết hai phần ba quãng đường thì ở độ cao $\frac23$. Đó cũng là trung bình cộng độ cao của ba góc, $\frac13\left(1+\frac12+\frac12\right)$, và tam giác nào cũng vậy.

![Hình 3. Cánh buồm trải phẳng, chia làm bốn mảnh. Trong mỗi mảnh có ghi độ ướt ở trọng tâm.](figs/03-vi.svg)

| Mảnh | Độ cao ba góc | Độ cao trọng tâm | Nước, kg |
|---|---|---:|---:|
| trên | $1$; $\frac12$; $\frac12$ | $2/3$ | $0{,}144$ |
| dưới, bên trái | $\frac12$; $0$; $0$ | $1/6$ | $0{,}036$ |
| dưới, bên phải | $\frac12$; $0$; $0$ | $1/6$ | $0{,}036$ |
| ở giữa | $0$; $\frac12$; $\frac12$ | $1/3$ | $0{,}072$ |

Cộng lại được $0{,}2165\cdot\left(\frac23+\frac16+\frac16+\frac13\right)=0{,}2165\cdot\frac43$, khoảng $0{,}289$ ki-lô-gam. Nồi súp hụt $290$ gam. Bà bếp trả lại Oliver cái thìa.

Hay đây chỉ là may mắn, chia nhỏ hơn thì ra số khác? Với cánh buồm này thì không. Bốn trọng tâm có độ cao trung bình là $\frac13$, và đó cũng là độ cao trọng tâm của cả cánh buồm. Nếu chia một tam giác nhỏ thành bốn thì bên trong tam giác ấy điều này lại lặp lại. Vậy với mười sáu mảnh hay sáu mươi tư mảnh, tổng vẫn y nguyên. Có được thế là nhờ độ ướt tăng đều. Nói chung thì mỗi lần chia tổng lại đổi một chút, rồi dừng dần ở một số khi các mảnh nhỏ đi, giống như tổng các tấm ván hôm thứ tư.

Con số mà các tổng "độ ướt ở đây nhân diện tích mảnh này" dừng lại được gọi là **tích phân mặt**, trong sách còn có tên là tích phân mặt loại một. Với hàm số $f$ trên mặt $S$, người ta viết

$$\iint_S f\,dS,$$

trong đó $dS$ là mảnh vải nhỏ hôm thứ tư. Nếu $f$ ở đâu cũng bằng $1$ thì mỗi mét vuông được tính là một, và tích phân chính là diện tích. Nếu $f$ là độ ướt thì tích phân là lượng nước. Đem chia cho diện tích thì được số trung bình, ở đây là $0{,}289:0{,}866\approx\frac13$.

::: {.verse}
**Lời bà bếp dặn**

| Muốn hay buồm ướt bao nhiêu
| Chớ nhìn một giọt mà liều nói to.
| Chỗ nào ướt, chỗ nào khô,
| Rộng hay là hẹp, phải dò cho xong.
| Góc trên dù nước ròng ròng
| Cũng không thay được mênh mông cánh buồm.
:::

## Nhìn từ trên xuống

Bà Nell có cách đếm của bà. Bà không đo trên vải, bà đo dưới đất. Dưới cánh buồm là tam giác có ba góc $(0;0)$, $(1;0)$ và $(0;1)$, và phía trên chỗ $(x;y)$ thì buồm cao $1-x-y$. Bà bảo Oliver cộng các độ cao trên những ô đất nhỏ. Tổng ấy là thể tích khoảng trống dưới buồm. Khoảng trống này là một hình chóp có đáy $\frac12$ mét vuông và chiều cao $1$, nên bằng $\frac13\cdot\frac12\cdot1=\frac16$.

"Một phần sáu ki-lô-gam," Oliver nói, "là $167$ gam." Nghe vậy, bà bếp lại với tay lấy cái thìa.

![Hình 4. Một ô đất nhỏ và mảnh buồm phía trên. Cây sào của buồm dài √3, nên mảnh buồm rộng gấp √3 lần ô đất. Cây sào được vẽ bằng nửa độ dài thật.](figs/04-vi.svg)

Các độ cao đều đúng, nhưng cậu đã nhân chúng với những mảnh đất, mà nước thì có nằm trong đất đâu. Cánh buồm có hai độ dốc $-1$ và $-1$, nên theo quy tắc hôm thứ ba, cây sào là $(1;1;1)$, dài $\sqrt3$. Mảnh buồm nào cũng rộng gấp $\sqrt3$ lần khoảnh đất bên dưới. Và $\sqrt3\cdot\frac16\approx0{,}289$ lại đúng. Vậy đây là cách tính tích phân mặt bằng hai sợi chỉ: lấy giá trị của $f$ tại chỗ ấy trên vải, nhân với độ dài cây sào tại đó, rồi lấy tích phân trên miền phẳng $D$:

$$\iint_S f\,dS=\iint_D f\bigl(\mathbf r(u;v)\bigr)\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$

Trên cánh buồm phẳng, cây sào ở đâu cũng dài như nhau. Trên chiếc lều tròn, càng ra mép sào càng dài, khi ấy độ dài này phải ở lại trong dấu tích phân. Sáng sớm hôm ấy sương đọng trên lều tròn, càng gần cỏ càng nhiều. Giả sử ở cách cột một khoảng $s$, mỗi mét vuông vải đọng $\frac1{10}(1+s^2)$ ki-lô-gam sương: trên đỉnh là $0{,}1$, ngoài mép, nơi $s=3$, là $1$. Cây sào dài $s\sqrt{1+s^2}$, như hôm thứ tư, còn $\theta$ đi đúng một vòng. Vậy sương nặng

$$\int_0^{2\pi}\!\!\int_0^3\frac{1+s^2}{10}\cdot s\sqrt{1+s^2}\;ds\,d\theta=\frac{2\pi}{10}\cdot\frac{10^{5/2}-1}5\approx39{,}6$$

ki-lô-gam, vì $\frac15(1+s^2)^{5/2}$ có độ dốc là $s\,(1+s^2)^{3/2}$. Nếu quên cây sào thì Oliver chỉ tính ra $15{,}6$.

## Chiếc đèn biết đứng yên

Giờ tới lượt bà bếp nhờ một việc. Phía trên chiếc bàn dài sẽ treo một ngọn đèn, chao đèn là nửa quả bóng bằng kim loại mỏng, bán kính $20$ xăng-ti-mét, miệng quay xuống. Bà muốn chao đèn nằm trên hai chốt giữa một cái chạc, để chỉ cần một ngón tay là quay được ánh sáng về phía vị khách nào cũng được, và đèn đứng yên ở đó. Chốt đặt cao quá thì lần nào chao cũng quay về chỗ cũ. Chốt đặt thấp quá thì chao lật nhào. Chốt phải nằm đúng độ cao của **điểm cân bằng**. Sách gọi điểm này là khối tâm. Độ cao ấy chính là độ cao trung bình của kim loại tính từ miệng chao; đó là một định luật vật lý, ở đây ta tạm tin.

Lại là trung bình. Oliver đưa que chỉ chạy trên chao đèn từ đỉnh xuống miệng, một phần tư vòng tròn, chia thành bốn bước góc bằng nhau, mỗi bước $22{,}5°$, và ghi độ cao ở giữa mỗi dải.

| Dải, tính từ đỉnh | Độ cao ở giữa | Phần kim loại |
|---|---:|---:|
| $0°$ tới $22{,}5°$ | $19{,}6$ cm | $8\,\%$ |
| $22{,}5°$ tới $45°$ | $16{,}6$ cm | $22\,\%$ |
| $45°$ tới $67{,}5°$ | $11{,}1$ cm | $32\,\%$ |
| $67{,}5°$ tới $90°$ | $3{,}9$ cm | $38\,\%$ |

Trung bình cộng bốn độ cao của cậu là $12{,}8$ xăng-ti-mét. Cậu đặt chốt ở đó, và lần nào chao đèn cũng quay về, chiếu thẳng xuống đôi ủng của cậu. Đây đúng là lỗi với cánh buồm. Dải trên cùng là một cái chỏm nhỏ, dải sát miệng là một cái đai dài, vậy mà cậu lại coi chúng ngang nhau. Cột cuối có được từ hôm thứ tư: phần kim loại nằm giữa hai độ cao bằng $2\pi a$ nhân với hiệu hai độ cao, nên một dải chiếm bao nhiêu phần chiều cao thì cũng chiếm bấy nhiêu phần kim loại. Tính theo các phần này, trung bình là $19{,}6\cdot0{,}08+16{,}6\cdot0{,}22+11{,}1\cdot0{,}32+3{,}9\cdot0{,}38\approx10{,}3$, và chia dải mịn hơn thì số này hạ dần về $10$.

![Hình 5. Bên trái là các dải của Oliver, góc bằng nhau nhưng kim loại không bằng nhau. Bên phải là chao đèn trên chốt, nhìn dọc theo hai chốt nên cái chạc chỉ hiện ra thành một đường: ở 12,8 cm thì chao quay về, ở 10 cm thì để sao đứng vậy.](figs/05-vi.svg)

Alice không cần những dải như của Oliver. Cô cắt chao đèn thành các lát cao bằng nhau, mỗi lát $5$ xăng-ti-mét. Ta đã biết lát nào cũng có lượng kim loại như nhau, $2\pi\cdot20\cdot5\approx628$ xăng-ti-mét vuông. Vậy mọi độ cao đều được tính ngang nhau, và trung bình của các độ cao từ $0$ tới $20$ là $10$, bằng nửa bán kính.

"Còn bánh pudding?" bà bếp hỏi. Bà đã lấy chao đèn thứ hai làm khuôn đổ bánh, và muốn biết phải xiên hai cái que vào đâu để lật được bánh trên không. Nhưng bánh pudding đặc ruột, nên chuyện lại khác. Các lát của bánh là những cái đĩa, và cái đĩa dưới cùng rộng nhất.

| Lát | Độ cao ở giữa | Chao đèn, cm² | Bánh, cm³ |
|---|---:|---:|---:|
| $0$ tới $5$ | $2{,}5$ | $628$ | $6152$ |
| $5$ tới $10$ | $7{,}5$ | $628$ | $5367$ |
| $10$ tới $15$ | $12{,}5$ | $628$ | $3796$ |
| $15$ tới $20$ | $17{,}5$ | $628$ | $1440$ |

![Hình 6. Chao đèn và bánh pudding cắt thành bốn lát như nhau. Các thanh cho biết mỗi lát có bao nhiêu.](figs/06-vi.svg)

Cái đĩa ở độ cao $h$ có diện tích $\pi(400-h^2)$, và cột cuối là tích phân của diện tích này trên từng lát. Lấy độ cao nhân với lượng bánh, cộng lại rồi chia cho cả cái bánh $16\,755$, ta được khoảng $7{,}7$ xăng-ti-mét. Khi các lát mỏng dần, hai tổng trở thành hai tích phân:

$$\frac{\int_0^{20}h\cdot\pi(400-h^2)\,dh}{\int_0^{20}\pi(400-h^2)\,dh}=\frac{40\,000\,\pi}{\frac13\cdot16\,000\,\pi}=7{,}5,$$

tức ba phần tám bán kính. Vậy bánh có điểm cân bằng thấp hơn chao đèn, dù nhìn bên ngoài hai thứ giống hệt nhau. Tích phân mặt chỉ tính lớp vỏ. Với một khối đặc thì cần tích phân bội ba, như ở Chương 11.

## Con đường đã đi

![Hình 7. Từ nồi súp bị hụt tới chiếc đèn biết đứng yên.](figs/07-vi.svg)

Bà bếp ghi vào sổ: súp, $290$ gam, ở trong buồm. Rồi bà múc cho Oliver một bát, từ phần súp còn lại.

Buổi chiều, gió nổi lên và ép vào chiếc lều tròn lớn. Gió lọt qua lớp vải mới, vì vải tuy chắc nhưng không kín, và trong lều các ngọn nến ngả nghiêng. Bà Nell muốn biết bao nhiêu gió đi qua một lớp vải như thế. Mà đến cái dấu hai bạn cũng chưa thống nhất được: gió đi vào với Alice đang ở trong lều, lại là gió đi mất với Oliver đang ở ngoài. Ai đúng đây?

## Bí mật toán học

> **Tích phân mặt.** Cho $\mathbf r$ trên $D$ là một mặt chính quy $S$ và $f$ là hàm số liên tục trên mặt ấy. Khi đó
>
> $$\iint_S f\,dS=\iint_D f\bigl(\mathbf r(u;v)\bigr)\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$
>
> **Đồ thị** $z=g(x;y)$ trên $D$: $\ dS=\sqrt{1+g_x^2+g_y^2}\,dx\,dy$. **Nhiều mảnh** chỉ gặp nhau ở mép: cộng các tích phân lại.
>
> **Trung bình** của $f$ trên $S$: $\ \dfrac1{\text{diện tích }S}\displaystyle\iint_S f\,dS$.
>
> **Điểm cân bằng (khối tâm).** Nếu $\rho$ là khối lượng trên mỗi đơn vị diện tích thì $M=\iint_S\rho\,dS$ là khối lượng của cả mặt, và $\bar z=\frac1M\iint_S z\,\rho\,dS$; $\bar x$ và $\bar y$ cũng tính như vậy.
>
> **Nửa quả bóng** bán kính $a$: lớp vỏ mỏng có $\bar z=\frac a2$, khối đặc có $\bar z=\frac{3a}8$.

"Liên tục" nghĩa là không có bước nhảy, và khi đó ta tạm tin, như hôm thứ tư, rằng các tổng sẽ dừng lại ở một số. Chữ Hy Lạp $\rho$ (đọc là "rô") cho biết vải ở một chỗ nặng bao nhiêu, còn gạch ngang trên $z$ nghĩa là trung bình. Nếu vải ở đâu cũng nặng như nhau thì $\rho$ biến mất khỏi kết quả.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số trên một mặt | Giấy thấm ở từng độ cao | Nói rõ ở đây ướt tới đâu |
| Tích phân mặt | Độ ướt nhân vải, từng mảnh một | Lượng nước, lượng sương, khối lượng |
| Độ dài cây sào | 167 gam thành 289 gam | Đếm vải chứ không đếm đất |
| Trung bình | Góc hẹp góp ít thôi | Tính mỗi chỗ theo diện tích |
| Điểm cân bằng | Chiếc đèn trên hai chốt | Treo lớp vỏ sao cho đứng yên |

## Thử nghĩ xem

1. Giả sử cánh buồm chỗ nào cũng ướt như nhau, $0{,}4$ ki-lô-gam trên mỗi mét vuông. Buồm giữ bao nhiêu nước, và có cần tới tích phân không?
2. Một hộp thiếc có bán kính $1$, cao $2$, nắp và đáy cùng một thứ kim loại. Hãy tính $\iint z\,dS$ trên cả chiếc hộp, với $z=0$ ở đáy.
3. Điểm cân bằng của cả quả bóng mỏng bán kính $a$ đặt trên mặt đất nằm ở đâu? Còn của chiếc hộp trong câu 2?

::: {.answers}
**Lời giải.** 1. $0{,}4\cdot0{,}866\approx0{,}35$ ki-lô-gam. Độ ướt không đổi thì đưa được ra ngoài tích phân, và chỉ còn lại diện tích. 2. Đáy có $z=0$ nên cho $0$. Nắp có diện tích $\pi$ và ở đâu cũng có $z=2$, nên cho $2\pi$. Thành hộp có diện tích $2\pi\cdot2=4\pi$ và độ cao trung bình $1$, nên cho $4\pi$. Tất cả là $6\pi$. 3. Quả bóng: ở độ cao $a$, chính là tâm, vì mỗi chỗ đều có một chỗ đối xứng nằm xa tâm đúng bằng thế ở phía bên kia. Chiếc hộp: cả diện tích là $4\pi+2\pi=6\pi$, và $6\pi:6\pi=1$, đúng giữa chiều cao.
:::

## Ghi chú lịch sử

**Cuốn sách thất lạc.** Archimedes đã tìm ra các điểm cân bằng và diện tích của mình bằng cách nào? Suốt một thời gian dài người ta chỉ biết những chứng minh của ông. Mùa hè năm 1906, Johan Ludvig Heiberg ở Copenhagen phát hiện một bản chép tay từ thế kỷ thứ mười, trong đó có một tác phẩm đã mất, cuốn "Phương pháp". Archimedes kể rằng có những điều ông thấy rõ trước hết nhờ một phương pháp cơ học. Ông nói đó chưa phải là chứng minh, sau đó còn phải chứng minh bằng hình học. Nhưng nếu đã biết trước đôi điều về câu hỏi thì tìm chứng minh dễ hơn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Archimedes of Syracuse", MacTutor History of Mathematics.*

**Trái đất không yên.** Tu sĩ dòng Tên Paul Guldin nghĩ về điểm cân bằng suốt nhiều năm. Năm 1622, ông cho in một tác phẩm về điểm cân bằng của trái đất. Ông tin rằng vật lớn nào cũng tìm cách đưa điểm cân bằng của mình về tâm của vũ trụ. Từ đó ông suy ra trái đất lúc nào cũng phải nhúc nhích một chút. Quy tắc nổi tiếng nhất của ông, in năm 1640, tính thể tích của một vật tròn xoay từ quãng đường mà điểm cân bằng đi được. Pappus đã biết quy tắc ấy từ rất lâu trước đó, và các nhà sử học từng tranh luận xem có phải Guldin đã đọc ở đó rồi quên đi hay không.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Paul Guldin", MacTutor History of Mathematics.*
