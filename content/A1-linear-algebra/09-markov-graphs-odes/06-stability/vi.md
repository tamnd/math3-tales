---
title: Bác gác đêm phải đợi những gì
form: 2
quote: "Chín giờ nó là chó con, nửa đêm nó là sói. Tôi nghĩ nên mời bà dậy trước khi nó thành sư tử."
by: "Bác Hobb, thưa với bà thị trưởng"
---

Đội kèn của lính cứu hỏa có mười một người thì chín người đánh trống. Tối mùng một tháng sáu, họ diễu một lượt qua phố Đèn Lồng, qua hiệu sách, vòng quanh đài phun nước. Khi chiếc trống cuối cùng khuất sau góc phố thì trong phố chẳng còn thứ gì đứng yên như cũ.

Ngọn đèn lắc lư trên móc. Mặt nước đài phun gợn từng vòng. Một chậu hoa đã xê sang trái một gang tay, cánh cửa hiệu sách bật ra bật vào, và mười người đang kể cho nhau nghe rằng có con chó con hoảng quá chạy mất rồi.

Phố Đèn Lồng có một người gác đêm tên là Hobb. Nhiệm vụ của bác ghi trên một tấm thẻ: *Sau mỗi lần náo động, đợi đến khi mọi thứ yên hẳn rồi hãy đi ngủ.* Bác Hobb rất muốn đi ngủ. Vì vậy bác hỏi cô bé Alice và giáo sư Abel: thứ nào thì phải đợi, thứ nào chẳng bao giờ trở lại, và vì thứ nào thì nên đánh thức bà thị trưởng?

## Ba cột trên tấm thẻ

Alice xem từng thứ một. Với mỗi thứ cô ghi một con số $y$, cho biết thứ ấy đang lệch khỏi trạng thái nghỉ bao nhiêu. Tốc độ của con số nào cũng bằng một số cố định nhân với chính nó, $y'=\lambda y$. Vậy sau thời gian $t$ ta có $y(0)\,e^{\lambda t}$, và mọi chuyện đều do số $\lambda$ quyết định.

| Chuyện gì | $\lambda$ | Rồi sẽ ra sao |
|---|---|---|
| Gợn sóng trên mặt nước | −0,5 mỗi giây | Sau 6 giây còn một phần hai mươi |
| Chậu hoa | 0 | Vẫn lệch sang trái một gang tay |
| Lời đồn | 0,1823 mỗi giờ | Mỗi giờ số người kể tăng thêm một phần năm |

$\lambda$ âm thì $e^{\lambda t}$ tắt dần, $\lambda$ dương thì lớn dần, còn $\lambda=0$ thì đứng yên ở số $1$. Gợn sóng sắp hết. Chậu hoa đến sáng vẫn đứng đó. Đáng lo là lời đồn, tuy êm nhất. ($0{,}1823$ là số làm cho $e^\lambda=1{,}2$, tức là mỗi giờ thêm một phần năm.) Lúc chín giờ tối có mười người biết. Đến nửa đêm sẽ là $17$ người, và con chó con thành con sói. Đến sáu giờ sáng sẽ là $10\,e^{9\cdot0{,}1823}\approx52$ người, và con sói thành sư tử. Đến chín giờ tối hôm sau sẽ là $795$ người, mà to bằng ngần ấy thì chẳng còn con vật nào nữa.

![Hình 1. Ba số phận của một cú đẩy nhỏ: tắt dần, ở nguyên, hoặc lớn lên.](figs/01-vi.svg)

Một trạng thái nghỉ gọi là **ổn định** nếu sau mỗi cú đẩy nhỏ mọi thứ đều tự trở về trạng thái ấy. (Nhiều sách gọi đây là *ổn định tiệm cận*.) Mặt nước lặng thì ổn định. Chậu hoa thì không, và sự im lặng trước khi có lời đồn cũng không.

## Phần biết quay

Ngọn đèn không vừa cột nào. Nó có trở về, nhưng lại đi quá chỗ của mình, rồi quay lại, hết lần này đến lần khác, mỗi lần gần hơn một chút. Muốn tả ngọn đèn phải có hai con số, vị trí và vận tốc, nên quy tắc là $\mathbf x'=A\mathbf x$ với một ma trận. Hai trị riêng là $-0{,}1\pm2i$ mỗi giây.

Lấy $\lambda=a+bi$. Khi ấy $e^{\lambda t}$ là tích của hai thừa số:

$$e^{\lambda t}=e^{at}\cdot(\cos bt+i\sin bt).$$

Vì sao ở đây lại có cosin? Ở Chương 8, nhân với $i$ là quay một phần tư vòng quanh số $0$. Bây giờ hãy coi $z=e^{ibt}$ là một điểm đang chuyển động. Tốc độ của điểm ấy là $ib\cdot z$, nên lúc nào điểm cũng đi vuông góc với đoạn thẳng nối mình với số $0$, như con chó chạy khi sợi dây dắt căng thẳng. Đi như thế là chạy trên một đường tròn. Điểm bắt đầu ở $1$, và sau thời gian $t$ thì quay được góc $bt$. Điểm của đường tròn ở góc ấy chính là $\cos bt+i\sin bt$.

Thừa số thứ hai này không bao giờ lớn lên hay nhỏ đi. Vậy $b$ chỉ cho biết đèn lắc nhanh hay chậm, còn việc có tắt dần hay không là do $a$ quyết định. Số $a$ gọi là **phần thực** của $\lambda$, viết là $\operatorname{Re}\lambda$. Với ngọn đèn, phần thực là $-0{,}1$, và sau nửa phút chỉ còn một phần hai mươi độ lắc.

![Hình 2. Mỗi điểm của mặt phẳng này là một số λ. Đường cong nhỏ cho thấy cú đẩy sẽ ra sao. Bên trái đường kẻ đậm, cú đẩy tắt dần. Hàng dưới cùng giống hàng trên cùng, vì a − bi lắc y như a + bi.](figs/02-vi.svg)

Nếu hệ có nhiều con số thì trạng thái là tổng của nhiều phần, mỗi vector riêng một phần, và mỗi phần có $e^{\lambda t}$ riêng. Mọi phần đều tắt thì tổng cũng tắt. Chỉ một phần không tắt là đủ hỏng: cú đẩy nào chạm tới phần ấy thì hệ không trở về nữa. Vậy

$$\mathbf x'=A\mathbf x\ \text{ ổn định khi và chỉ khi }\ \operatorname{Re}\lambda<0\ \text{ với mọi trị riêng }\lambda\text{ của }A.$$

Chiếc bút chì dựng trên đầu nhọn có một trị riêng âm và một trị riêng dương. Nếu bút hơi nghiêng mà được đẩy vừa đúng một cái thì bút đứng thẳng lại. Đó là phần tắt dần. Nhưng hơi thở nào cũng mang theo một chút của phần kia, và phần ấy lớn mãi cho đến khi bút nằm lăn ra bàn. Chưa ai dựng được bút chì trên mũi nhọn rồi yên tâm bỏ đi.

## Ông hàng sách và cái ốc vặn

Cánh cửa hiệu sách bật ra bật vào, đập cả vào giá sách. Cửa có một lò xo kéo về giữa, và một ống dầu hãm cho chậm lại. Trên ống có cái ốc: vặn ốc thì dầu đặc hơn hoặc loãng hơn. Gọi $x$ là vị trí cánh cửa, $v$ là vận tốc, $c$ là độ đặc của dầu, ta có

$$\begin{pmatrix}x\\v\end{pmatrix}'=\begin{pmatrix}0&1\\-1&-c\end{pmatrix}\begin{pmatrix}x\\v\end{pmatrix}.$$

Bác Hobb cầm đồng hồ, ông hàng sách vặn ốc.

| Độ đặc $c$ | Trị riêng | Cánh cửa làm gì | Gần khép sau |
|---:|---|---|---:|
| 0 | $\pm i$ | Bật ra bật vào không dứt | không bao giờ |
| 0,4 | $-0{,}2\pm0{,}98i$ | Đi quá điểm giữa, mỗi lần một ít hơn | 14 giây |
| 2 | $-1$ (kép) | Trở về mà không đi quá | 5 giây |
| 5 | $-0{,}21$ và $-4{,}79$ | Bò từng tí một | 15 giây |

(Gần khép nghĩa là từ lúc ấy trở đi, cửa chỉ còn hở chưa đến một phần hai mươi so với lúc đầu.) Ai cũng tưởng càng nhiều dầu thì càng chóng yên. Nhưng dầu đặc quá thì trên đường về cánh cửa cũng bị giữ lại. Phần tắt sau cùng quyết định thời gian phải đợi, và với $c=5$ đó là phần chậm, $-0{,}21$.

![Hình 3. Cánh cửa với bốn nấc vặn ốc. Đường đứt nét là lúc cửa khép.](figs/03-vi.svg)

::: {.verse}
**Cánh cửa hiệu sách**

| Không dầu, cửa đập thình thình,
| Sáng ra còn đập, giật mình cả khu.
| Ít dầu, kẽo kẹt lắc lư,
| Đung đưa nhỏ lại, như ru một hồi.
| Dầu vừa, cửa khép êm thôi.
| Dầu nhiều, đặc quánh, cửa ơi, lề mề!
| Đi từ sập tối, nặng nề,
| Nhắn rằng sáng sớm sẽ về uống trà.
:::

Với ma trận hai hàng, thậm chí chẳng cần tính trị riêng. Tổng hai trị riêng là **vết** của ma trận, tức tổng các số trên đường chéo chính, còn tích của chúng là định thức, tức $ad-bc$ với ma trận $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ (Chương 7 và Chương 8). Hai số âm thì tổng âm, tích dương, và trong các số thực, chỉ hai số âm mới được cả hai điều ấy. Một cặp $a\pm bi$ có tổng $2a$ và tích $a^2+b^2$, tích này dương. Vậy hệ như thế ổn định khi và chỉ khi vết âm và định thức dương. Cánh cửa có vết $-c$ và định thức $1$. Chỉ một giọt dầu cũng đủ làm cửa ổn định.

## Mỗi giờ bác Hobb mới đi qua một lần

Bác Hobb không đứng nhìn suốt. Bác đi một vòng rồi mới xem mọi thứ ra sao. Với người đi theo từng bước, mỗi bước là một phép nhân với một ma trận $M$ nào đó, $\mathbf x_{k+1}=M\mathbf x_k$. Sau $k$ bước, mỗi phần được nhân với $\lambda^k$, và thừa số này tắt dần khi và chỉ khi độ lớn của $\lambda$ nhỏ hơn $1$, viết là $\lvert\lambda\rvert<1$. (Độ lớn của $a+bi$ là $\sqrt{a^2+b^2}$, tức môđun ở Chương 8.)

Thế là có hai quy tắc, và phải biết quy tắc nào trả lời câu hỏi nào. Với quy tắc cho tốc độ, số $-2$ rất tốt. Với quy tắc cho từng bước thì số ấy là tai họa, vì mỗi bước mọi thứ lớn gấp đôi và văng sang phía bên kia.

![Hình 4. Những số λ làm cú đẩy tắt dần. Bên trái là quy tắc cho tốc độ, bên phải là quy tắc cho từng bước.](figs/04-vi.svg)

Hai quy tắc ấy vẫn là họ hàng. Nếu một thứ có trị riêng $\lambda$ trong quy tắc tốc độ, và cứ sau thời gian $h$ ta mới nhìn một lần, thì ta thấy từng bước với thừa số $e^{h\lambda}$. Độ lớn của thừa số là $e^{h\operatorname{Re}\lambda}$, vì thừa số biết quay có độ lớn $1$. Mà $e$ mang số mũ thì nhỏ hơn $1$ khi và chỉ khi số mũ âm, tức là $\operatorname{Re}\lambda<0$.

## Trà trên giấy

Oliver muốn giúp một tay, mà cậu có sẵn bút chì. Cậu bảo biết tốc độ rồi thì cứ tính từng bước là xong. Cậu thử với hai bình trà của bà Clara, hai bình nối với nhau bằng thanh đồng. Chúng ở $80$ và $20$ độ, và nhiệt chuyển sang với tốc độ $0{,}15$ lần độ chênh mỗi phút. Cậu bước mỗi bước mười phút cho chóng.

| Phút | Giấy của Oliver | Hai bình trà |
|---:|---:|---:|
| 0 | 80 và 20 | 80 và 20 |
| 10 | −10 và 110 | 51,5 và 48,5 |
| 20 | 170 và −70 | 50,1 và 49,9 |
| 30 | −190 và 290 | 50,0 và 50,0 |

Sau mười phút, một bình đóng băng, bình kia sôi thành hơi. Sau hai mươi phút, hai bình đổi vai cho nhau. Trong khi đó trà vẫn ở trên bàn, lặng lẽ ấm đều.

Các tốc độ đều đúng cả. Nhưng Oliver đã đem tốc độ đổi thành từng bước, nên phải hỏi quy tắc cho từng bước. Độ chênh giữa hai bình có $\lambda=-0{,}3$. Một bước $h$ phút cộng thêm $h\lambda$ lần độ chênh vào chính nó, nên thừa số là $1+h\lambda$, và với $h=10$ thì được $1-3=-2$. Nếu bước hai phút thì thừa số là $0{,}4$, và trên giấy trà cũng yên. Mỗi bước phải ngắn hơn $6{,}67$ phút. Cách tính này gọi là **phương pháp Euler**. Máy tính dùng cách này và những cách cùng họ để tính cầu, tính máy bay, là những thứ chẳng ai muốn thấy nổ tung, dù chỉ trên giấy.

![Hình 5. Bình thứ nhất ngoài đời và trên hai tờ giấy. Với bước mười phút, tờ giấy nổ tung.](figs/05-vi.svg)

## Điều quy tắc không hứa

Quy tắc chỉ nói về lúc cuối. Trước hiệu bánh có một cái chuông nhỏ treo dưới tấm bạt che lớn. Cả hai han gỉ đến mức không lắc được nữa, ai đẩy thì chỉ biết từ từ bò về. Nhưng chuông còn lệch chỗ thì còn kéo theo tấm bạt, và ma trận của cả hai là $\begin{pmatrix}-1&20\\0&-1\end{pmatrix}$. Hai trị riêng đều bằng $-1$. Hãy đẩy chuông một khoảng $1$. Sau thời gian $t$, chuông ở $e^{-t}$, còn tấm bạt ở $20\,t\,e^{-t}$. Lúc đầu thừa số $t$ mạnh hơn, và khi $t=1$ thì tấm bạt đã vọt lên tới $20/e\approx7{,}4$. Sau đó $e^{-t}$ mới thắng. Bác Hobb ghi vào thẻ: chớ vội đứng ở dưới.

![Hình 6. Một hệ ổn định mà lúc đầu lại vọt lên. Chuông bò về và kéo theo tấm bạt, về sau cả hai cùng gần như yên.](figs/06-vi.svg)

Nếu phần thực đúng bằng $0$ thì ta ở ngay ranh giới, và quy tắc chỉ nói rằng hệ không trở về. Chậu hoa đứng nguyên chỗ mới. Cánh cửa không dầu bật ra bật vào mãi. Có thứ ở ranh giới lại lăn đi luôn, như chiếc xe đẩy trên sàn nhẵn. Khi ấy phải xem cả các vector riêng.

Quy tắc cũng chỉ đúng với những cú đẩy nhỏ. Lời đồn không thể mỗi giờ thêm một phần năm mãi được, vì thành phố chỉ có chừng ấy đôi tai.

## Vì sao thành phố ngủ được

Tấm thẻ của bác Hobb đã kín chữ, Alice bèn lật sang mặt sau. Cô nhớ lại những thứ khác trong thành phố năm ấy cũng đã trở về yên. Thứ nào cũng có một phần ở lại, vì có một thứ không bao giờ mất đi: toàn bộ xác suất, toàn bộ trọng lượng, toàn bộ hơi nóng. Xét cho đúng quy tắc thì cả bốn đều không ổn định, vì phần có $\lambda=1$ khi đi từng bước, hoặc $\lambda=0$ khi tính tốc độ, không hề tắt. Nếu ai rót thêm trà nóng thì hai bình chẳng bao giờ về lại mức giữa cũ. Nhưng mọi phần khác đều tắt, và bảng này cho thấy các phần ấy tắt nhanh thế nào.

| Chuyện gì | Đi thế nào | Phần ở lại | Các phần khác |
|---|---|---|---|
| Ông Arthur đang ở đâu | Mỗi giờ một bước | $\lambda=1$ | Độ lớn $0{,}5$ |
| Ai nổi tiếng | Mỗi lượt một bước | $\lambda=1$ | Độ lớn nhiều nhất $0{,}85$ |
| Bể tắm trên các đảo | Mỗi khắc một bước | $\lambda=1$ | Nhiều nhất $0{,}8$ |
| Hai bình trà của bà Clara | Tốc độ mỗi phút | $\lambda=0$ | $-0{,}3$ |

Vậy với cả thành phố, câu hỏi là thế này: phần nào ở lại, và phần còn lại có tắt không?

## Con đường đã đi

![Hình 7. Một vòng đi tuần của bác gác đêm.](figs/07-vi.svg)

::: {.verse}
**Một vòng đi tuần**

| Vòng nước rồi sẽ lặng,
| Ngọn đèn rồi sẽ yên.
| Thứ nào cứ lớn mãi,
| Thì gọi thị trưởng lên.
|
| Ồn ào đâu đáng ngại,
| Hãy xem dấu từng phần.
| Dấu trừ cho tất cả,
| Thì tôi đi rửa chân.
:::

Bác Hobb đã gọi bà thị trưởng thật. Sáu giờ sáng, bà đứng trên bậc thềm tòa thị chính, giơ con chó con lên cho mọi người xem. Suốt đêm nó ngủ trong chiếc trống to nhất. Lúc ấy đã có $52$ người nghe chuyện con sư tử, và họ ra về, hơi thất vọng. Bác Hobb lấy chân đẩy chậu hoa về chỗ cũ, nhìn dọc phố một lần, rồi đi ngủ.

Alice chưa buồn ngủ. Cô muốn tận mắt thấy một thứ quên đi điểm xuất phát của mình. Liệu có làm được ngay trên bàn bếp, với một đồng xu và một túi đậu không?

## Bí mật toán học

> **Ổn định:** $\mathbf x'=A\mathbf x$ gọi là ổn định nếu $\mathbf x(t)\to\mathbf 0$ với mọi điểm xuất phát, còn $\mathbf x_{k+1}=M\mathbf x_k$ gọi là ổn định nếu $\mathbf x_k\to\mathbf 0$ với mọi điểm xuất phát. (Nhiều sách gọi là ổn định tiệm cận.)
>
> **Với tốc độ:** $\mathbf x'=A\mathbf x$ ổn định khi và chỉ khi $\operatorname{Re}\lambda<0$ với mọi trị riêng $\lambda$ của $A$.
>
> **Với từng bước:** $\mathbf x_{k+1}=M\mathbf x_k$ ổn định khi và chỉ khi $\lvert\lambda\rvert<1$ với mọi trị riêng $\lambda$ của $M$.
>
> **Hai hàng:** nếu $A$ là ma trận thực $2\times2$ thì $\mathbf x'=A\mathbf x$ ổn định khi và chỉ khi $\operatorname{tr}A<0$ và $\det A>0$.
>
> **Phương pháp Euler:** $\mathbf x_{k+1}=(I+hA)\mathbf x_k$ ổn định khi và chỉ khi $\lvert1+h\lambda\rvert<1$ với mọi trị riêng $\lambda$ của $A$.

Mũi tên nghĩa là "đến gần bao nhiêu cũng được", $\operatorname{tr}A$ là vết, $\det A$ là định thức, còn $I$ là ma trận đơn vị, nhân vào không làm thay đổi gì. Các quy tắc này đúng với mọi ma trận vuông, kể cả khi thiếu vector riêng. Khi ấy bên cạnh $e^{\lambda t}$ có thêm thừa số như $t$, giống trường hợp tấm bạt che, nhưng nếu $\operatorname{Re}\lambda<0$ thì cuối cùng hàm mũ vẫn thắng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ổn định | Gợn sóng lan ra rồi hết | Hỏi xem một cú đẩy nhỏ dẫn đến đâu |
| Phần thực | Ngọn đèn lắc ngày một hẹp | Phân biệt tắt dần và lớn lên |
| Vết và định thức | Cái ốc vặn trên cánh cửa | Thử nhẩm ma trận hai hàng |
| $\lvert\lambda\rvert<1$ | Người gác mỗi giờ qua một lần | Trả lời cùng câu hỏi cho từng bước |
| Phương pháp Euler | Băng và hơi nước trên một tờ giấy | Biết bước phải ngắn đến đâu |
| Vọt lên rồi mới yên | Tấm bạt trước hiệu bánh | Nhớ rằng ổn định không có nghĩa là yên ngay |

## Thử nghĩ xem

1. Một hệ có các trị riêng $-3$, $-0{,}01$, $-1+5i$ và $-1-5i$. Hệ có ổn định không? Bác Hobb phải đợi phần nào?
2. Một ma trận hai hàng có vết $-4$ và định thức $-5$. Hệ $\mathbf x'=A\mathbf x$ có ổn định không?
3. Oliver tính $y'=-4y$ bằng phương pháp Euler. Mỗi bước của cậu phải ngắn đến đâu?

::: {.answers}
**Lời giải.** 1. Hệ ổn định, vì mọi phần thực đều âm. Bác phải đợi phần ứng với $-0{,}01$. Phần ấy cần khoảng $300$ đơn vị thời gian mới còn một phần hai mươi, khi các phần khác đã hết từ lâu. 2. Không. Tích các trị riêng âm, nên có một trị riêng dương. (Đó là $1$ và $-5$.) 3. Thừa số là $1-4h$, và độ lớn của nó nhỏ hơn $1$ khi và chỉ khi $0<h<\frac12$.
:::

## Ghi chú lịch sử

**Bộ điều tốc biết nhảy múa.** Máy hơi nước phải chạy đều một tốc độ, và bộ điều tốc sửa lại khi máy chạy nhanh quá hay chậm quá. Năm 1868, James Clerk Maxwell hỏi khi nào một chiếc máy có bộ phận ấy là ổn định. Ông viết rằng một sự xáo trộn có thể tiếp diễn theo bốn cách: tăng dần, giảm dần, dao động ngày một mạnh, hoặc dao động ngày một yếu. Chỉ cách thứ hai và thứ tư là chấp nhận được. Kỹ sư Fleeming Jenkin từng chỉnh cho một bộ điều tốc sửa sai ngày một nhanh, đến lúc nó rơi vào "một chuyển động nhảy múa" và trục chính giật từng cơn. Bốn cách của Maxwell chính là các đường cong ở bên trái và bên phải đường kẻ đậm trong Hình 2.

*Nguồn: J. C. Maxwell, "On Governors", Proceedings of the Royal Society of London 16, 1868.*

**Câu hỏi về một khối chất lỏng quay.** Năm 1882, Pafnuty Chebyshev hỏi người học trò cũ Aleksandr Lyapunov: hình dạng của một khối chất lỏng đang quay sẽ ra sao khi nó quay nhanh thêm một chút? Câu hỏi ấy theo Lyapunov nhiều năm, và luận văn đầu tiên của ông bàn về sự ổn định của những hình dạng như thế. Luận án tiến sĩ thì bàn về mọi loại chuyển động. Luận án mang tên "Bài toán tổng quát về sự ổn định của chuyển động", bảo vệ ngày 12 tháng 10 năm 1892. Một trăm năm sau, các nhà toán học vẫn viết bài kỷ niệm luận án này. Thời sinh viên ông là bạn của Markov. Chính nhờ xích Markov mà ta biết được đôi điều về ông Arthur. Cả hai đều hỏi: khi một việc cứ diễn ra mãi thì cái gì còn lại?

*Nguồn: J. J. O'Connor và E. F. Robertson, "Aleksandr Mikhailovich Lyapunov", MacTutor.*
