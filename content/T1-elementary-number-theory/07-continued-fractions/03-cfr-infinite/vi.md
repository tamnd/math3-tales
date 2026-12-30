---
title: Ngọn tháp không có tầng cuối
form: 2
quote: "Tôi reo trước, thế nên tôi không đời nào chịu im trước."
by: "Quả chuông bên trái"
---

Khách là một ông thợ lát nền, và ông mang tới nửa viên gạch. Nửa kia ông để ở nhà, vì ông đã cắt đôi một viên gạch vuông theo đường chéo. Ông muốn đặt một cái máy có hai bánh răng để lát nền: bánh lớn lăn một vòng thì hết đường cắt, bánh nhỏ lăn một vòng thì hết cạnh viên gạch. "Tôi chỉ cần biết hai số răng thôi," ông nói. "Tôi chờ được."

Bây giờ ông thợ đã có một chiếc ghế êm để ngồi. Bác Urradom lấy cạnh ngắn đo đường cắt dài, như vẫn làm xưa nay. Được một lần, thừa một mẩu. Mẩu ấy đặt vào cạnh ngắn được hai lần, thừa một mẩu nhỏ hơn. Mẩu nhỏ hơn đặt vào mẩu trước được hai lần. Mẩu tiếp theo được hai lần. Mẩu sau nữa vẫn hai lần.

Bác Urradom viết $1$ lên nóc một ngọn tháp mới, bên dưới viết $2$, rồi $2$, rồi $2$. Dải giấy bò ra khỏi nhà. Oliver cho rằng viên gạch bị cắt lệch. Alice thì không chắc. Liệu ngọn tháp này chỉ dừng muộn hơn mọi khi, hay sẽ không bao giờ dừng? Mà nếu thế thì đó có còn là một con số nữa không?

## Mẩu thừa quay trở lại

Đo thì không trả lời được, vì chừng chín tầng là mẩu thừa đã mảnh hơn sợi tóc. Phải nghĩ thôi.

Cho cạnh ngắn dài $1$. Theo định lý Pythagoras, hình vuông dựng trên đường cắt rộng bằng hai hình vuông dựng trên hai cạnh ngắn gộp lại, tức là $1+1=2$. Vậy độ dài đường cắt là số mà bình phương lên thì được $2$. Số ấy gọi là căn bậc hai của $2$, viết là $\sqrt2$, khoảng $1{,}414$. Phần nguyên là $1$, mẩu thừa là $\sqrt2-1$. Bây giờ phải lấy $1$ chia cho mẩu thừa. Muốn thế, ta nhân mẩu thừa với $\sqrt2+1$:

$$(\sqrt2-1)(\sqrt2+1)=2+\sqrt2-\sqrt2-1=1.$$

Do đó số này là $1$ chia cho số kia:

$$\frac{1}{\sqrt2-1}=\sqrt2+1.$$

Phần nguyên của $\sqrt2+1$ là $2$. Còn thừa bao nhiêu? Thừa $\sqrt2+1-2$, tức là $\sqrt2-1$. Lại đúng mẩu thừa lúc nãy.

Tầng tiếp theo vì thế lại là $2$, bên dưới lại thừa đúng mẩu ấy, và cứ thế mãi mãi:

$$\sqrt2=[1;2,2,2,2,\dots]$$

Điều này nhìn bằng mắt cũng thấy. Lấy một hình chữ nhật có hai cạnh $1$ và $\sqrt2+1$, rồi cắt đi hai hình vuông. Miếng còn lại có hình dáng y hệt, chỉ nhỏ hơn, nên lại cắt được hai hình vuông, và cứ thế tiếp.

![Hình 1. Lấy cạnh ngắn đo đường cắt. Sau bước đầu, mẩu nào cũng đặt vào mẩu trước đúng hai lần.](figs/01-vi.svg)

![Hình 2. Cắt đi hai hình vuông, hình dáng cũ vẫn còn. Vì thế cắt mãi không hết. Số 1 và 2 in đậm chỉ để đếm hình vuông.](figs/02-vi.svg)

Ngọn tháp dừng khi và chỉ khi số của nó là phân số của hai số nguyên. Vì thế $\sqrt2$ không phải là một phân số. Người ta gọi $\sqrt2$ là **số vô tỉ**. Trên đời không có cặp bánh răng nào làm vừa ý ông thợ, và phải một lúc lâu mới có người dám nói cho ông biết.

## Hai quả chuông

Nhưng ta có thể cắt ngang ngọn tháp ở một chỗ nào đó. Những tầng trên cho các giản phân $\frac11,\frac32,\frac75,\frac{17}{12},\frac{41}{29}$. Phía trên bàn thợ, bác Urradom treo hai quả chuông để thử bánh. Quả bên trái tên là Thiếu, reo khi bánh lớn ít răng quá. Quả bên phải tên là Thừa. Sai nhiều thì reo to, sai ít thì reo nhỏ.

Quả nào phải reo, ta biết được mà không cần đến số thập phân. Số $\frac pq$ nhỏ hơn $\sqrt2$ khi và chỉ khi $p^2$ nhỏ hơn $2q^2$.

| Cặp bánh | $p^2$ | $2q^2$ | Cách $\sqrt2$ | Chuông nào reo? |
|---|---:|---:|---:|---|
| $\frac11$ | $1$ | $2$ | $0{,}41421$ | Thiếu |
| $\frac32$ | $9$ | $8$ | $0{,}08579$ | Thừa |
| $\frac75$ | $49$ | $50$ | $0{,}01421$ | Thiếu |
| $\frac{17}{12}$ | $289$ | $288$ | $0{,}00245$ | Thừa |
| $\frac{41}{29}$ | $1681$ | $1682$ | $0{,}00042$ | Thiếu |

Hai quả chuông thay nhau reo, đều đặn, lần sau nhỏ hơn lần trước. (Hai cột bình phương lần nào cũng chỉ lệch nhau $1$. Câu hỏi 3 ở cuối truyện sẽ hỏi vì sao.)

![Hình 3. Các giản phân của căn bậc hai của 2 nằm lần lượt bên dưới rồi bên trên đường kẻ. (Khoảng cách nhỏ được vẽ to hơn thật.)](figs/03-vi.svg)

Vì sao lại thay nhau? Ta thử dừng ở tầng $1$. Kể cả những gì treo bên dưới thì ở tầng này thật ra là $2{,}414$. Ta chỉ giữ $2$, tức là nhỏ quá. Đi lên, ta lấy $1$ chia cho $2$, được $0{,}5$, trong khi đáng lẽ phải lấy $1$ chia cho $2{,}414$, chỉ được $0{,}414$. Bây giờ lại thành lớn quá, và cộng cả nóc vào ta được $1{,}5$ thay vì $1{,}414$.

Lật ngược một số thì nhỏ quá hóa lớn quá, lớn quá hóa nhỏ quá. Dừng ở nóc thì không phải lật lần nào, kết quả nhỏ quá. Từ tầng $1$ lên phải lật một lần, từ tầng $2$ lên phải lật hai lần, nên hai quả chuông cứ đổi phiên. Lý lẽ này không riêng gì $\sqrt2$: số nào có tháp không dừng cũng thế.

::: {.verse}
**Hai quả chuông**

| Chuông này gọi thiếu, kia thừa,
| Hai bên đối đáp từ trưa đến giờ.
| Tiếng sau khẽ tựa sợi tơ,
| Cái khe ở giữa nào ngờ hẹp đi.
|
| Ở trong khe ấy có gì?
| Có con số đứng lầm lì một thân.
| Bánh răng cứ tới thật gần,
| Mà không chiếc bánh nào lần tới nơi.
:::

## Còn cách bao xa?

Một giản phân nhỏ quá, giản phân kế tiếp lớn quá, vậy con số thật nằm giữa hai giản phân ấy. Mà hai giản phân cạnh nhau thì cách nhau đúng $1$ chia cho cả hai mẫu số, vì khi nhân chéo, hai tích chỉ lệch $1$. Giữa $\frac{41}{29}$ và giản phân tiếp theo, $\frac{99}{70}$, khoảng cách là $\frac{1}{29\cdot70}=\frac1{2030}$. Vậy $\frac{41}{29}$ cách $\sqrt2$ chưa đến $\frac1{2030}$.

Nhờ thế, ngọn tháp không dừng cũng là một con số. Mẫu số mới bằng số ở tầng mới nhân với mẫu vừa có, cộng với mẫu trước đó. Mỗi tầng ít nhất là $1$, nên mẫu số mới ít nhất cũng bằng tổng hai mẫu số trước. Do đó các mẫu số lớn lên không chậm hơn dãy $1,1,2,3,5,8,13$, và cái khe giữa hai quả chuông hẹp hơn bất cứ bề rộng nào bạn kể ra. Trong một cái khe như thế chỉ có chỗ cho một con số. Con số ấy chính là điều ta muốn nói khi viết $[1;2,2,2,\dots]$.

![Hình 4. Nhìn ba lần qua kính lúp, lần sau mạnh hơn lần trước. Đoạn màu xám trên trục này được vẽ to ra ở trục dưới. Khe giữa hai giản phân cạnh nhau khép lại vào một điểm.](figs/04-vi.svg)

Cuối cùng ông thợ chọn cặp $17$ và $12$ răng. Với viên gạch có cạnh một mét, đường cắt sẽ sai $2{,}5$ milimét. Cặp $41$ và $29$ chỉ sai $0{,}4$ milimét. Ông hỏi giá cả hai cặp rồi bảo nền nhà ông làm là để cho người đi giày.

## Oliver tự viết một ngọn tháp

Từ đầu đến giờ, có số trước rồi mới có tháp. Oliver muốn làm ngược lại. Cậu viết $0,1,2,3,4,5$ rồi cứ thế tiếp xuống một dải giấy. $[0;1,2,3,4,5,\dots]$ là số nào? Biết đâu chẳng là số nào cả. Cậu có hỏi ai đâu.

Theo quy tắc, các giản phân là $\frac01,\frac11,\frac23,\frac7{10},\frac{30}{43},\frac{157}{225}$. Hai quả chuông lại thay nhau reo như trước. Hai giản phân cuối là $0{,}6977$ và $0{,}6978$, chỉ cách nhau $\frac1{9675}$. Đứng giữa chúng là con số của Oliver, $0{,}69777\dots$, một con số chưa có ai đặt mua bao giờ.

Danh sách dài vô tận nào cũng cho một con số như vậy, miễn là các số dưới nóc đều nguyên và ít nhất là $1$. Mẫu số vẫn lớn dần nên khe khép lại. (Ở chỗ khe khép lại có một điểm thật, chứ đường thẳng không thủng lỗ: điều này ở đây ta tạm tin.) Nhưng điều kiện ấy không bỏ được. Nếu treo số $-1$ dưới số $1$, ở đó ta có $1+\frac1{-1}=0$, mà không ai chia cho $0$ được.

Ai đem đo con số của Oliver thì nhận lại đúng danh sách của Oliver. Như vậy mỗi số vô tỉ có đúng một ngọn tháp không dừng, và mỗi ngọn tháp không dừng là của đúng một số vô tỉ.

## Ngọn tháp chậm nhất

Alice hỏi ngọn tháp nào đơn giản nhất. Đó là ngọn tháp tầng nào cũng là $1$: $[1;1,1,1,\dots]$. Gọi số của ngọn tháp ấy là $\varphi$ (đọc là "phi"). Dưới nóc lại treo chính ngọn tháp ấy, nên $\varphi=1+\frac1\varphi$. Nhân hai vế với $\varphi$, ta được $\varphi^2=\varphi+1$, tức là $\varphi^2-\varphi=1$.

Trong chương này ta còn gặp lại những phương trình có bình phương, nên hãy giải thử một lần bằng giấy. Lấy một hình vuông cạnh $\varphi$. Phương trình nói rằng cắt đi một dải rộng $1$ thì còn lại diện tích $1$. Chẻ đôi dải ấy theo chiều dài, rồi cắt một nửa ở bên phải, một nửa ở phía dưới. Ở góc có một ô vuông nhỏ $\frac12\times\frac12$ bị cắt hai lần, nên phải trả lại $\frac14$. Phần còn lại vẫn là một hình vuông, diện tích $1+\frac14=\frac54$, cạnh $\varphi-\frac12$:

$$\left(\varphi-\frac12\right)^2=\frac54,\qquad \varphi=\frac12+\frac{\sqrt5}2.$$

Đây là **tỉ số vàng**, khoảng $1{,}618$.

![Hình 5. Cắt nửa dải ở bên phải, nửa dải ở phía dưới: hình vuông xanh còn lại có diện tích 1 + 1/4.](figs/05-vi.svg)

Bảng này ghi các mẫu số theo từng tầng, cho tỉ số vàng, cho $\sqrt2$ và cho $\pi=[3;7,15,1,292,\dots]$. (Số $\pi$, khoảng $3{,}14159$, cho biết chu vi hình tròn dài gấp mấy lần đường kính.)

| Ngọn tháp | Tầng $0$ | Tầng $1$ | Tầng $2$ | Tầng $3$ | Tầng $4$ |
|---|---:|---:|---:|---:|---:|
| Tỉ số vàng | $1$ | $1$ | $2$ | $3$ | $5$ |
| $\sqrt2$ | $1$ | $2$ | $5$ | $12$ | $29$ |
| $\pi$ | $1$ | $7$ | $106$ | $113$ | $33\,102$ |

Số trên các tầng càng lớn thì mẫu số càng mau lớn, và khe càng mau khép. Tới tầng $4$, ta đã biết $\pi$ đúng tới chín chữ số thập phân. Tỉ số vàng lúc ấy mới tới $\frac85$ và còn sai $0{,}018$. Mẫu số mới của tháp này chỉ vừa bằng tổng hai mẫu số trước, và đó là dãy số Fibonacci. Không ngọn tháp vô tận nào lớn chậm hơn thế được.

## Con đường đã đi

![Hình 6. Từ nửa viên gạch đến một ngọn tháp cho mỗi con số.](figs/06-vi.svg)

Một số không phải là phân số thì ngọn tháp không dừng, nhưng như vậy cũng chẳng sao. Cắt ngang ở đâu thì sai ở đó, mà ta biết sai về phía nào và sai chừng bao nhiêu.

::: {.verse}
**Ngọn tháp chậm nhất**

| Tầng nào cũng số một,
| Một rồi lại một thôi.
| Tháp người ta bảy, tám,
| Vèo một cái, xa rồi.
|
| Riêng tháp này thong thả,
| Bước nhỏ nhất trên đời,
| Đi hoài không dừng lại
| Cứ như là đi chơi.
:::

Khuya, hai quả chuông vẫn còn reo, nhưng phải ghé tai sát vào mới nghe được. Trong lúc ấy Oliver đã cắt xong một chiếc bánh ba mươi răng. Tháp của $\sqrt2$ nhảy từ $29$ sang $70$, không có chiếc bánh ba mươi răng nào, và cậu khá tự hào về điều đó. Biết đâu một chiếc bánh ngoài tháp lại chạy tốt hơn bánh trong tháp?

## Bí mật toán học

> **Định lý 1.** Cho số vô tỉ $x$ có các giản phân $\frac{p_n}{q_n}$, và gọi $x_{n+1}$ là số đứng ở tầng $n+1$ trước khi lấy phần nguyên. Khi đó với mọi $n\ge0$
>
> $$x-\frac{p_n}{q_n}=\frac{(-1)^n}{q_n(x_{n+1}q_n+q_{n-1})}$$
>
> và do đó
>
> $$\frac1{q_n(q_n+q_{n+1})}<\left|x-\frac{p_n}{q_n}\right|<\frac1{q_nq_{n+1}}\le\frac1{q_n^2}.$$
>
> **Định lý 2.** Các giản phân có $n$ chẵn tăng dần và nhỏ hơn $x$, các giản phân có $n$ lẻ giảm dần và lớn hơn $x$. Các mẫu số thỏa mãn $q_n\ge F_{n+1}$, trong đó $F_1=F_2=1$ và $F_{k+2}=F_{k+1}+F_k$.
>
> **Định lý 3.** Cho các số nguyên $a_0,a_1,a_2,\dots$ với $a_n\ge1$ khi $n\ge1$. Khi đó tồn tại duy nhất một số vô tỉ $x=[a_0;a_1,a_2,\dots]$, và các thương riêng của $x$ chính là các số $a_n$ ấy.
>
> **Ví dụ.** $\sqrt2=[1;2,2,2,\dots]$ và $\dfrac{1+\sqrt5}2=[1;1,1,1,\dots]$.

Định lý 3 nói rằng danh sách và con số luôn đi với nhau. Phần treo dưới nóc là $1$ chia cho một số lớn hơn $1$, nên nằm giữa $0$ và $1$. Vì thế nóc phải là phần nguyên, và tầng nào ở dưới cũng thế.

Thừa số $(-1)^n$ chính là quả chuông: bằng $1$ khi $n$ chẵn, lúc giản phân nhỏ quá, và bằng $-1$ khi $n$ lẻ. Công thức trong Định lý 1 có được nhờ con số trong lỗ. Ta viết cả ngọn tháp thành các tầng trên với $x_{n+1}$ treo bên dưới, $x=\frac{x_{n+1}p_n+p_{n-1}}{x_{n+1}q_n+q_{n-1}}$, rồi trừ đi $\frac{p_n}{q_n}$. Dòng thứ hai kẹp sai số vào giữa hai cận, mà cận trái ít nhất bằng một nửa cận phải. Vì thế sai số không bao giờ nhỏ hơn cận phải quá nhiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số vô tỉ | Mẩu thừa cũ quay lại, nên đo mãi không xong | Biết rằng không cặp bánh răng nào khớp hẳn |
| Sai số đổi chiều | Chuông Thiếu bên trái, chuông Thừa bên phải | Kẹp một số vào giữa hai phân số |
| Độ lớn của sai số | Cái khe rộng bằng $1$ chia cho cả hai mẫu số | Biết cặp bánh tốt đến đâu mà chưa cần chữ số nào |
| Danh sách vô tận là một số | Danh sách của Oliver, hai tiếng chuông khép lại | Tự tạo ra số vô tỉ theo ý mình |
| Tỉ số vàng | Tầng nào cũng là $1$ | Ngọn tháp chậm nhất, để so với các tháp khác |

## Thử nghĩ xem

1. $\sqrt2-1$ và $\frac1{\sqrt2}$ có những ngọn tháp nào?
2. Một người bạn của Oliver viết số $3$ lên mọi tầng: $3,3,3,3,\dots$ Số của ngọn tháp ấy thỏa mãn phương trình nào, và đó là số nào?
3. Trong bảng, $p^2$ và $2q^2$ luôn lệch nhau $1$. Sau cặp bánh $\frac pq$ là cặp $\frac{p+2q}{p+q}$. Bạn hãy thử vài cặp, rồi xem qua một bước như thế $p^2-2q^2$ trở thành gì.

::: {.answers}
**Lời giải.** 1. $\sqrt2-1=[0;2,2,2,\dots]$, vì chỉ có cái nóc thay đổi. Còn $\frac1{\sqrt2}=[0;1,2,2,2,\dots]$, vì lấy $1$ chia cho một số lớn hơn $1$ thì chỉ việc đặt thêm nóc $0$ lên trên ngọn tháp của số ấy. 2. $x=3+\frac1x$, nên $x^2=3x+1$ và $x=\frac{3+\sqrt{13}}2$, khoảng $3{,}303$. 3. Từ $\frac75$ ta được $\frac{17}{12}$, và cứ thế. $(p+2q)^2-2(p+q)^2=p^2+4pq+4q^2-2p^2-4pq-2q^2=-(p^2-2q^2)$. Qua mỗi bước chỉ có dấu thay đổi. Lúc đầu là $1-2=-1$, nên về sau chỉ có thể là $1$ hoặc $-1$.
:::

## Ghi chú lịch sử

**Cataldi và căn bậc hai của 18.** Năm 1613, nhà toán học Pietro Antonio Cataldi ở Bologna in một cuốn sách nhỏ về cách ngắn nhất để tìm căn bậc hai của một số. Trong sách, ông viết căn bậc hai của $18$ thành $4$ cộng với một phân số cứ kéo dài mãi dưới vạch ngang, tầng nào cũng là số $8$, trên mỗi vạch là số $2$. (Tháp của chúng ta chỉ cho phép số $1$ đứng trên vạch, nên tháp của ông là họ hàng.) Ông tính những phân số có được khi dừng giữa chừng, và nhận ra chúng lần lượt lớn hơn rồi nhỏ hơn căn bậc hai ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pietro Antonio Cataldi", MacTutor History of Mathematics Archive.*

**Ngọn tháp bị nghi ngờ.** Khoảng năm 1655, William Brouncker, người về sau là chủ tịch đầu tiên của Hội Hoàng gia Anh, tìm ra một ngọn tháp vô tận cho $\frac4\pi$. Nóc là $1$, các tầng dưới đều là $2$, còn trên các vạch ngang là bình phương của các số lẻ: $1,9,25,49$ và tiếp nữa. Christiaan Huygens rất nghi ngờ. Ông chỉ chịu tin khi Brouncker dùng ngọn tháp của mình tính đúng mười chữ số thập phân đầu tiên của $\pi$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Brouncker", MacTutor History of Mathematics Archive.*
