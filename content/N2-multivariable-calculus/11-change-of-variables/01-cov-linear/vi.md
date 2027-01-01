---
title: Khối băng nghiêng
form: 2
quote: "Tôi không bao giờ cãi nhau với băng. Tôi chờ băng trôi xong, rồi tính tiền chỗ mới."
by: "Người đo băng, nói với một vị khách đòi lại tiền"
---

Người đo băng nhất định không cho mang hộp vào. Alice và Oliver đã vác chồng hộp ấy từ kho tuyết lên đây, những chiếc hộp vuông thành sắc cạnh, và dọc đường gặp đống tuyết nào hai bạn cũng đem hộp ra đo. Nhưng sông băng của bác hình tròn. Đặt chiếc hộp nào ở mép băng thì cũng có một góc hộp chìa ra ngoài, lơ lửng trên đám đá, trông đến buồn cười.

"Hay là đo bằng vòng tròn, được không ạ?" Oliver hỏi.

"Được, nhưng trước hết phải biết một cái hộp méo đáng giá bao nhiêu," người đo băng đáp. "Cháu tập với cái hộp thẳng đã, cái này chỉ hơi nghiêng thôi." Bác sống trong căn nhà gỗ ngay mép sông băng và cho những ai cần băng thuê lại từng khoảnh, giá một đồng một mét vuông. Sáng hôm ấy bác có một khoảnh nhỏ cho thuê, vừa đủ chỗ cho một đĩa bơ và một gia đình bình sữa.

Khoảnh băng này không có hàng rào. Ranh giới của nó là bốn vết nứt dài trên mặt băng, mỗi vết nứt cắm một lá cờ có đánh số. "Từ cờ cam số 0 đến cờ cam số 1," Oliver đọc, "và từ cờ xanh số 0 đến cờ xanh số 3. Một nhân ba là ba." Cậu trả ba đồng. Cô bé Alice thì nhìn khoảnh băng, và trông nó chẳng có vẻ gì là ba mét vuông. Vậy diện tích của nó là bao nhiêu?

## Mỗi chỗ có thêm hai con số

Khắp mặt sông băng có hai họ vết nứt thẳng cắt nhau, và cờ được đánh số theo một quy tắc. Lấy cửa nhà gỗ làm gốc, đếm $x$ mét về phía đông và $y$ mét về phía bắc. Ai đi dọc một vết nứt cờ cam sẽ thấy tổng $x+y$ không đổi, và tổng ấy được ghi lên cờ. Dọc một vết nứt cờ xanh thì $x-2y$ không đổi. Thế là mỗi chỗ trên mặt băng có thêm hai con số:

$$u=x+y,\qquad v=x-2y$$

Thử lấy chỗ cách cửa $1$ mét về phía đông và $1$ mét về phía nam. Ở đó $x=1$ và $y=-1$, nên $u=1-1=0$ và $v=1+2=3$. Đây là nơi vết nứt cờ cam số 0 gặp vết nứt cờ xanh số 3, cũng là một góc của khoảnh băng.

![Hình 1. Khoảnh băng nhìn từ trên xuống, phía bắc ở trên. Nó nằm giữa cờ cam số 0 và số 1, giữa cờ xanh số 0 và số 3.](figs/01-vi.svg)

| Góc | $x$ | $y$ | $u=x+y$ | $v=x-2y$ |
|---|---:|---:|---:|---:|
| A | 0 | 0 | 0 | 0 |
| B | 1 | −1 | 0 | 3 |
| C | 5/3 | −2/3 | 1 | 3 |
| D | 2/3 | 1/3 | 1 | 0 |

Alice lấy một tờ giấy trắng, đếm $u$ sang phải, đếm $v$ lên trên, rồi chấm bốn góc ấy vào. Khoảnh băng nghiêng bỗng đứng thẳng dậy. Trên giấy, nó là một hình chữ nhật rộng $1$, cao $3$. Hình chữ nhật thì dễ đo, vì cắt ở đâu cũng được những lát dài bằng nhau. Việc gọi tên cùng những chỗ ấy bằng hai con số mới gọi là **đổi biến**.

![Hình 2. Bốn góc ấy trên giấy. Mỗi chỗ của khoảnh băng ứng với một điểm trong hình chữ nhật này.](figs/02-vi.svg)

Oliver đã trả tiền cho tờ giấy.

Muốn đo chính khoảnh băng, Alice dùng một sợi dây. Cạnh từ A đến B đi $1$ mét về phía đông và $1$ mét về phía nam, nên theo Pythagoras, cạnh ấy dài $\sqrt2$ mét. Đường ngắn nhất để sang bên kia, từ vết nứt cam số 0 đến vết nứt cam số 1, đi nửa mét về phía đông và nửa mét về phía bắc, tức là $\sqrt{\frac14+\frac14}=\sqrt{\frac12}$ mét. Cưa cái góc chìa ra ở một đầu, đẩy sang ghép vào đầu kia, ta được một hình chữ nhật có đúng hai cạnh ấy:

![Hình 3. Mẩu băng cưa ở đầu bên trái được ghép vào đầu bên phải. Khoảnh băng thành hình chữ nhật có hai cạnh √2 và √½, khoảng 1,41 và 0,71 mét.](figs/03-vi.svg)

$$\sqrt2\cdot\sqrt{\tfrac12}=\sqrt1=1$$

Khoảnh băng có diện tích một mét vuông. Người đo băng trả lại hai đồng. Phần trên giấy có diện tích gấp ba lần phần trên băng. Nhưng phải chăng đó chỉ là chuyện riêng của khoảnh này?

## Chồng băng bị tựa nghiêng

Sau nhà gỗ có một chồng mười tấm băng, mỗi tấm dài $2$ mét, rộng $1$ mét, dày $10$ xentimét. Cả chồng là một cái hộp đứng thẳng, cao $1$ mét, chứa $2\cdot1\cdot1=2$ mét khối băng. Oliver tựa vào đó để suy nghĩ. Cậu nghĩ lâu đến nỗi tấm nào cũng trượt đi một chút so với tấm ngay bên dưới.

![Hình 4. Vẫn mười tấm băng ấy, trước và sau khi Oliver suy nghĩ. Ở độ cao nào, diện tích lát cắt cũng như trước.](figs/04-vi.svg)

Cái hộp bây giờ nghiêng hẳn, nhưng chẳng ai phải đo lại, vì vẫn là mười tấm băng ấy. Các tấm càng mỏng thì những bậc ở thành bên càng nhỏ. Còn với một cái hộp nghiêng có thành phẳng lì, lý do nằm ở Chương 10: thể tích là tổng của các lát cắt, nên nếu ở độ cao nào diện tích lát cắt cũng như cũ thì tổng cũng như cũ. Cách đẩy từng lớp trượt đi như thế gọi là **phép xô nghiêng**, sách đại số còn gọi là phép trượt. Hình dạng thay đổi, thể tích giữ nguyên. Trên một khoảnh băng phẳng, mỗi lớp là một dải hẹp, và phép xô nghiêng giữ nguyên diện tích. Trong lúc mọi người đẩy chồng băng về chỗ cũ, Alice ghi mấy câu:

::: {.verse}
**Chồng băng mười tấm**

| Chồng băng mười tấm sau nhà,
| Có người đứng tựa nghĩ qua nghĩ về.
| Nghĩ xong, băng ngả một bề,
| Tấm trên lệch hẳn khỏi lề ba gang.
|
| Bình con hốt hoảng kêu vang:
| "Băng ta hao mất, họ hàng ta ơi!"
| Tấm già thủng thẳng trả lời:
| "Vẫn mười tấm ấy, chỉ dời sang bên."
:::

Bây giờ lấy một ô băng vuông cạnh $1$ và làm theo quy tắc của những lá cờ, nhưng làm chậm, chia thành ba bước. Mỗi bước chỉ sửa một trong hai con số.

| Bước | Việc làm | Hai con số | Diện tích |
|---|---|---|---|
| 1 | Cộng số thứ hai vào số thứ nhất. Các dải nằm ngang bị đẩy trượt đi. | $x+y$ và $y$ | giữ nguyên |
| 2 | Nhân số thứ hai với $-3$. Các dải dọc dài gấp ba, và cả tờ giấy bị lật mặt. | $x+y$ và $-3y$ | gấp ba |
| 3 | Cộng số thứ nhất vào số thứ hai. Các dải dọc bị đẩy trượt đi. | $x+y$ và $x-2y$ | giữ nguyên |

![Hình 5. Ô băng vuông qua ba bước, vẽ cùng một tỉ lệ. Hai lần đẩy, một lần kéo giãn: diện tích từ 1 thành 3.](figs/05-vi.svg)

Dòng cuối chính là $u$ và $v$. Giờ lấy một ô khác, nhỏ hơn, nằm tít đằng xa trên sông băng. Bước 1 và bước 3 chỉ đẩy các dải trượt đi, mà đẩy thì diện tích nào cũng giữ nguyên. Ở bước 2, dải dọc nào cũng dài gấp ba, dù nó nằm đâu và ngắn đến mấy, nên diện tích nào cũng gấp ba. Chẳng bước nào hỏi ô vuông nằm ở đâu hay to chừng nào. Vậy ô băng nào cũng chiếm trên giấy một diện tích gấp ba lần diện tích của chính nó. Ta gọi con số này là **hệ số**.

Hệ số có thể đọc ngay từ quy tắc. Viết các số trong quy tắc thành một bảng, một hàng cho $u$ và một hàng cho $v$. Chương 7 của tập A1, tập về đại số tuyến tính, có một con số dành cho những bảng như thế, gọi là định thức. Nó cho biết bảng ấy phóng to diện tích lên mấy lần:

$$\det\begin{pmatrix}1&1\\1&-2\end{pmatrix}=1\cdot(-2)-1\cdot1=-3$$

Dấu trừ nhắc rằng tờ giấy đã bị lật mặt ở bước 2. Với diện tích, ta chỉ cần độ lớn, tức giá trị tuyệt đối, viết giữa hai gạch đứng: $\lvert-3\rvert=3$. Những quy tắc khác cùng kiểu cũng vậy. Khi định thức khác $0$, quy tắc là một chuỗi bước gồm xô nghiêng, kéo giãn theo một hướng, và đổi chỗ hai con số, mà đổi chỗ thì không làm diện tích thay đổi. Vì sao bảng nào cũng tháo ra được như thế, Chương 3 của A1 đã giải thích, và ở đây ta dùng lại kết quả ấy. Trong không gian ba chiều cũng thế, chỉ thay diện tích bằng thể tích.

## Hình nào cũng được, kể cả hình tròn

Nhưng trên sông băng đâu phải thứ gì cũng vuông. Sau nhà gỗ có một cái ao, từ giữa ao ra bờ đông là $3$ mét, ra bờ bắc là $2$ mét. Cứ như ai đó đã lấy một hình tròn bán kính $1$, kéo giãn gấp ba theo hướng đông tây và gấp đôi theo hướng bắc nam. Hình như thế gọi là **elip**. Phép kéo giãn này có định thức $3\cdot2=6$. Một thứ tròn có lớn lên đúng $6$ lần không?

Hãy trải những ô vuông nhỏ dưới hình tròn. Có ô nằm trọn bên trong, có ô ở mép chỉ nằm trong một phần. Diện tích hình tròn nằm giữa tổng các ô bên trong và tổng mọi ô có dính tới nó. Bây giờ kéo giãn hết thảy. Ô nào cũng lớn gấp $6$, và cái ao vẫn bị kẹp giữa hai tổng.

![Hình 6. Hình tròn bán kính 1 và cái ao. Ô đậm nằm trọn bên trong, ô nhạt chỉ nằm trong một phần. Ô nào cũng bị kéo giãn cùng hình tròn, với hệ số 6. Trên hình tròn, ô vuông có cạnh 1/5.](figs/06-vi.svg)

| Cạnh ô vuông | Các ô bên trong | Kể cả ô ở mép | Bên trong, nhân 6 | Kể cả mép, nhân 6 |
|---|---:|---:|---:|---:|
| 1/10 | 2,76 | 3,44 | 16,56 | 20,64 |
| 1/100 | 3,10 | 3,18 | 18,61 | 19,08 |

Khoảng cách giữa hai tổng khép dần lại, vì khi ô đủ nhỏ, tất cả các ô ở mép gộp lại cũng chỉ còn một diện tích bé tùy ý. Chương 10 đã nói mép như thế chẳng nặng gì: có thể phủ nó bằng những ô vuông có tổng diện tích nhỏ bao nhiêu cũng được. Hai tổng của hình tròn cùng dồn về $\pi$, hai tổng của cái ao cùng dồn về $6\pi$, khoảng $18{,}85$ mét vuông. Cũng theo cách ấy, một elip vươn $a$ mét về phía đông và $b$ mét về phía bắc có diện tích $\pi ab$. Hình nào có mép chẳng nặng gì thì cũng đo được như vậy.

## Lượt đi và lượt về

Mấy cái bình vừa yên vị trên khoảnh băng thì một đám mây nhỏ ghé qua và rắc tuyết xuống, đầu này nhiều hơn đầu kia. Ở mỗi chỗ, tuyết dày $(x+y)^2$ mét, nên sát cờ cam số 0 không có tuyết, còn sát cờ cam số 1 tuyết dày một mét. Cả khoảnh có bao nhiêu tuyết?

Trên giấy, đây là một phép tính ngắn. Độ dày ở mỗi chỗ là $u^2$, với $u$ là số trên cờ cam, còn khoảnh băng là hình chữ nhật. Cắt hình chữ nhật thành các lát có cùng $u$. Lát nào cũng dài $3$, nên tổng là $3\int_0^1u^2\,du=3\cdot\frac13=1$. Nhưng mỗi mẩu giấy ở đây có diện tích gấp ba mẩu băng của nó. Trên mặt băng chỉ có một phần ba của tổng ấy:

$$\begin{gathered}\iint_{\text{khoảnh}}(x+y)^2\,dx\,dy\\=\frac13\int_0^1\!\int_0^3u^2\,dv\,du=\frac13\end{gathered}$$

Một phần ba mét khối tuyết. Oliver lần này quyết không quên hệ số, nên đã nhân với $3$ và được ba mét khối. Nhưng diện tích khoảnh băng chỉ là một mét vuông, và không chỗ nào tuyết dày quá một mét. Ba mét khối thì không có chỗ mà nằm.

Nói đến hệ số thì phải nói rõ đi từ đâu sang đâu. Từ mặt băng sang tờ giấy, hệ số là $3$. Còn khi lấy tổng trên giấy để tính cho mặt băng, ta cần lượt về, từ hai số mới trở lại hai số cũ:

$$x=\frac{2u+v}3,\qquad y=\frac{u-v}3$$

Có thể thử lại bằng góc C: $u=1$ và $v=3$ cho $x=\frac53$ và $y=-\frac23$. Định thức của bảng này là $\frac23\cdot(-\frac13)-\frac13\cdot\frac13=-\frac13$, có độ lớn $\frac13$. Đi một lượt rồi về một lượt, diện tích khoảnh nào cũng như cũ, nên tích của hai hệ số bằng $1$.

![Hình 7. Hệ số đi kèm với mũi tên. Từ băng sang giấy, diện tích lớn gấp ba. Từ giấy về băng, diện tích còn một phần ba.](figs/07-vi.svg)

Thế nếu không có lượt về thì sao? Ngày trước người đo băng có một cậu học việc. Cậu ta sơn $x+y$ lên cờ cam và $2x+2y$ lên cờ xanh, thành ra mọi vết nứt đều song song. Chỗ $(1;\ 0)$ và chỗ $(0;\ 1)$ cùng mang hai số $1$ và $2$, mọi chỗ nằm giữa chúng cũng thế, và hai vị khách cầm vé giống hệt nhau đã đụng nhau trên băng. Trên giấy, cả sông băng dồn vào một đường thẳng, mà đường thẳng thì có diện tích bằng $0$. Định thức đã báo trước điều đó: $1\cdot2-1\cdot2=0$. Khi định thức bằng $0$, hai con số mới không chỉ ra được một chỗ nào, và quy tắc ấy không dùng để đo được.

## Con đường đã đi

![Hình 8. Từ khoảnh băng đến cái tổng. Hai khung cuối là hai hệ số mà Oliver đã nhầm.](figs/08-vi.svg)

Oliver còn lại hai đồng. Phía trên kia, chỗ sông băng vòng qua mỏm đá, các vết nứt không còn thẳng nữa. Chúng uốn cong như vân trên vỏ ốc, chỗ thì sít vào nhau, chỗ thì giãn ra xa, và ở đó cũng có người cắm cờ. Alice giơ tờ giấy ghi một định thức duy nhất của mình lên, ướm với sườn băng. Một tấm lưới mà mỗi chỗ một khác thì biết lấy con số nào làm hệ số?

## Bí mật toán học

> **Đổi biến tuyến tính.** Cho $A$ là một ma trận vuông có $\det A\ne0$, dẫn từ biến mới về biến cũ. Trong truyện, đó là bảng của lượt về, có định thức $-\frac13$, chứ không phải quy tắc ghi trên cờ. Cho $D$ là một miền bị chặn có biên với diện tích bằng $0$, và $A(D)$ là miền mà $A$ biến $D$ thành. Khi đó
>
> $$\text{diện tích }A(D)=\lvert\det A\rvert\cdot\text{diện tích }D$$
>
> và với mọi hàm $f$ liên tục và bị chặn trên $A(D)$, trong đó $f\circ A$ nghĩa là "$A$ trước, $f$ sau",
>
> $$\int_{A(D)}f=\lvert\det A\rvert\int_Df\circ A$$
>
> Trong không gian ba chiều và trong $\mathbb R^n$ cũng vậy, với thể tích thay cho diện tích.
>
> **Đi theo lượt ngược lại:** nếu quy tắc dẫn từ biến cũ sang biến mới, $(u;\ v)=B(x;\ y)$, như quy tắc ghi trên cờ có định thức $-3$, thì hệ số là $\dfrac1{\lvert\det B\rvert}$.
>
> **Elip:** elip có hai bán trục $a$ và $b$ có diện tích $\pi ab$.

Cách đọc các ký hiệu: trong truyện, $D$ là hình chữ nhật trên giấy, $A$ là lượt về mặt băng, còn $A(D)$ là khoảnh băng. Hai gạch đứng quanh $\det A$ nhắc rằng chỉ tính độ lớn. Ký hiệu $\int_{A(D)}f$ nghĩa là: chia khoảnh băng thành những mẩu nhỏ, lấy diện tích mỗi mẩu nhân với giá trị của $f$ ở đó, rồi cộng lại. Với $f\circ A$, ta đi từ giấy về mặt băng theo $A$ trước, rồi mới hỏi tuyết ở đó dày bao nhiêu. Vì thế độ dày ở hai vế giống nhau, chỉ diện tích là khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đổi biến | Khoảnh băng nghiêng thành hình chữ nhật trên giấy | Làm cho cận của tích phân đơn giản |
| Phép xô nghiêng | Mười tấm băng bị tựa vào | Thấy rằng nghiêng đi không mất diện tích |
| Hệ số | Mỗi ô băng chiếm ba ô giấy | Đổi từ diện tích này sang diện tích kia |
| Ô bên trong và ô ở mép | Cái ao kẹp giữa hai tổng | Đem hệ số áp dụng cho cả hình tròn |
| Lượt đi, lượt về | Hai mũi tên, 3 và 1/3 | Chọn đúng một trong hai hệ số |
| Định thức bằng 0 | Hai vị khách cùng một số vé | Nhận ra các con số không chỉ được chỗ nào |

## Thử nghĩ xem

1. Một khoảnh băng nằm giữa $x-y=0$ và $x-y=2$, giữa $x+3y=0$ và $x+3y=4$. Diện tích khoảnh ấy là bao nhiêu?
2. Oliver vẽ lại tờ giấy với đơn vị dài gấp đôi theo cả hai hướng. Hệ số từ băng sang tờ giấy này thay đổi thế nào? Diện tích khoảnh băng thì sao?
3. Một khối băng có đáy $2$ mét nhân $1$ mét, cao $3$ mét, nhưng bị nghiêng, mặt trên lệch về phía đông $1$ mét so với đáy. Khối ấy có bao nhiêu băng? Vì sao không cần biết nó nghiêng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Trên giấy, hình chữ nhật có diện tích $2\cdot4=8$. Bảng có hai hàng $(1;\ -1)$ và $(1;\ 3)$ có định thức $1\cdot3-(-1)\cdot1=4$, nên khoảnh băng có diện tích $8/4=2$ mét vuông. 2. Mọi diện tích trên giấy lớn gấp $4$, nên hệ số thành $12$, và hình chữ nhật có diện tích bằng $12$ ô vuông nhỏ lúc trước. Diện tích khoảnh băng vẫn là $12/12=1$ mét vuông: ta vẽ thế nào thì mặt băng cũng không thay đổi. 3. Ở độ cao nào, lát cắt cũng là $2$ mét nhân $1$ mét, nên thể tích là $2\cdot1\cdot3=6$ mét khối. Phép xô nghiêng chỉ dời các lát đi, không làm lát nào to ra hay nhỏ lại.
:::

## Ghi chú lịch sử

**Một cỗ bài.** Năm 1635, Bonaventura Cavalieri, giáo sư toán ở Bologna, in một cuốn sách về cách tìm diện tích và thể tích bằng việc so sánh các lát cắt. Nhà sử học Howard Eves giải thích ý ấy bằng một cỗ bài: đẩy thành bên của chồng bài cho cong đi thì chồng bài xộc xệch vẫn có thể tích như chồng bài ban đầu. Trên mặt phẳng cũng vậy, mỗi dải mảnh trượt dọc theo chính đường thẳng của nó. Phương pháp này chưa có nền móng chặt chẽ, và cuốn sách bị nhiều người phản đối, trong đó có Paul Guldin. Mười tấm băng trong truyện này chính là những lá bài của ông, còn tích phân của Chương 10 cho chúng cái nền móng ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bonaventura Francesco Cavalieri", MacTutor History of Mathematics, Đại học St Andrews.*
