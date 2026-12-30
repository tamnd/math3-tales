---
title: Về lâu về dài
form: 2
quote: "Tôi được mời đến đúng một ngày trong 5039 ngày. Tôi đến, tôi uống trà, và chẳng ai để dành cho tôi một chiếc bánh."
by: "Số 5039, trong sổ khách đến"
---

Tối ngày 5038, phải có người quyết định xem sáng mai bày ra bao nhiêu chén trà. Việc này khó hơn ta tưởng. Ở phòng hồ sơ ước số, ngày nào số 1 cũng đến uống trà. Số 2 cứ hai ngày đến một lần, số 3 cứ ba ngày một lần, và cứ thế mãi, mà chẳng số nào chịu báo trước. Vậy khách của ngày $n$ chính là các ước của $n$.

Từ hôm có hộp mực, Oliver đã có một quy tắc. Số khách trung bình tính đến ngày $x$ thì gần bằng $\log x$. Cậu còn cẩn thận cộng cả sổ khách: tính đến tối hôm ấy, trung bình mỗi ngày có 8,7 người. Thế là cậu bày chín cái chén rồi đi ngủ, dáng điệu của một nhà khoa học.

Ngày 5039 có hai người khách, số 1 và số 5039. Hai vị ngồi trước bảy cái chén không và nói chuyện khe khẽ. Oliver rút kinh nghiệm ngay. Tối hôm ấy cậu bày hai cái chén. Ngày 5040 có sáu mươi người khách. Các số từ 1 đến 10 đứng cả trên cầu thang, sau lưng họ là năm mươi vị nữa, cuối cùng là chính số 5040, vị này nói đây đều là bạn mình và chính mình đã rủ họ đến.

![Hình 1. Số khách của tám ngày liền nhau. Đường kẻ ngang là trung bình của mọi ngày tính đến lúc ấy.](figs/01-vi.svg)

"Số trung bình thì để làm gì," Oliver hỏi, mỗi tay một ấm trà, "nếu chẳng bao giờ đúng?"

## Đường kẻ yên lặng và những ngày ồn ào

Trong đám người trên cầu thang có giáo sư Abel. Ông không phải là ước của 5040, chỉ là ngửi thấy mùi trà. Ông hỏi mượn sổ khách và đặt hai cột số cạnh nhau.

| Ngày | Số khách | Trung bình của mọi ngày đến lúc ấy |
|---:|---:|---:|
| 5038 | 8 | 8,7 |
| 5039 | 2 | 8,7 |
| 5040 | 60 | 8,7 |
| 5041 | 3 | 8,7 |

Sáu mươi người khách ập đến một lúc, mà số trung bình chẳng buồn ngẩng lên. Số ấy phải chia họ cho 5040 ngày, và mỗi ngày chỉ được thêm chừng một phần trăm người khách. Vì thế mà số trung bình điềm tĩnh như vậy, và cũng vì thế mà đem dùng cho ngày mai thì chẳng được việc gì.

Rồi thời gian trôi đi, các ngày cũng không yên ắng hơn. Số nguyên tố thì có vô số, và ngày nào là số nguyên tố thì chỉ có hai người khách, dù muộn đến đâu. Mặt khác, hãy xem ngày $1\cdot2\cdot3\cdot4\cdot5\cdot6\cdot7=5040$. Số này chia hết cho mọi số từ 1 đến 7. Nếu cứ nhân tiếp cho đến 100 thì ta được một ngày có ít nhất một trăm người khách. Vậy mãi mãi vẫn có những ngày hai chén trà, và vẫn có những ngày đông bao nhiêu cũng được.

Trung bình cũng không phải là một ngày thường gặp. Oliver đếm: trong 5040 ngày đầu, có 3518 ngày vắng khách hơn mức trung bình, tức là mười ngày thì có bảy. Vài ngày lớn kéo số trung bình lên, cũng như một người khổng lồ ngồi trong lớp thì gần như cả lớp đều "thấp hơn trung bình".

![Hình 2. Bao nhiêu ngày có chừng ấy người khách? Phần lớn các ngày nằm bên trái số trung bình.](figs/02-vi.svg)

::: {.verse}
**Bài ca pha trà**

| Chín phần trà sẵn trên khay,
|     Hai người đến uống rồi quay ra về.
| Hôm sau hai chén đặt kề,
|     Sáu mươi khách kéo tràn trề cầu thang.
| Trung bình điềm đạm, khẽ khàng:
|     "Uống trà tôi chẳng ghé ngang bao giờ.
| Bao nhiêu ngày gộp một tờ,
|     Là tôi đó, cứ nằm chờ trong trang."
:::

Với một ngày thì số trung bình không dùng được. Nhưng với ông hàng trà, người giao hàng cho cả vạn ngày, thì số ấy vừa khéo. Bây giờ có thể đem câu hỏi của ông hàng mực ra hỏi. Nếu cứ thế không bao giờ dừng thì số trung bình sẽ ra sao?

## "Về lâu về dài" nghĩa là gì

Số trung bình cứ tăng, và tăng vượt mọi mức, vì $\log x$ cũng vậy. Thế nên tự số ấy chẳng dừng lại ở đâu cả. Nhưng ta có thể so với $\log x$, bằng cách lấy số này chia cho số kia.

| Đến ngày $x$ | Trung bình | Trung bình $\div\log x$ | Trung bình $-\log x$ |
|---:|---:|---:|---:|
| 10 | 2,70 | 1,173 | 0,3974 |
| 100 | 4,82 | 1,047 | 0,2148 |
| 1000 | 7,07 | 1,023 | 0,1612 |
| 10 000 | 9,37 | 1,017 | 0,1565 |
| 1 000 000 | 13,97 | 1,011 | 0,1545 |
| 1 000 000 000 | 20,88 | 1,007 | 0,1544 |

Cột thứ ba tiến về 1. Có lúc nào đến nơi không? Người ta không hỏi như thế. Người ta chơi một trò chơi. Bạn nêu một mức chênh cho phép, nhỏ bao nhiêu tùy bạn, một phần trăm chẳng hạn. Tôi phải chỉ ra một ngày mà kể từ đó cột này chênh với 1 ít hơn mức ấy, không phải chỉ vài ngày mà là mọi ngày về sau. Nếu bạn nêu mức nào tôi cũng đáp được thì 1 gọi là **giới hạn**.

Tôi đáp được. Ta đã biết số trung bình và $\log x$ chênh nhau nhiều nhất là 1. Chia cho $\log x$ thì chỗ chênh không quá $1/\log x$, mà $\log x$ tăng vượt mọi mức, nên chỗ chênh ấy rồi sẽ nhỏ hơn bất cứ mức nào bạn nêu. Viết bằng ký hiệu:

$$\lim_{x\to\infty}\frac{D(x)}{x\,\log x}=1$$

Ở đây $D(x)$ là số khách của mọi ngày cộng lại, tính đến ngày $x$. Người ta nói số ước có **cấp trung bình** là $\log n$. Câu ấy nói về nhiều ngày gộp lại, chứ không nói về riêng ngày nào.

Nhưng giới hạn này thì chẳng vội. Với mức một phần trăm, lý lẽ của ta đòi $\log x>100$, và ngày ấy có 44 chữ số. Thật ra chỉ cần đợi đến khoảng ngày thứ năm triệu. Lúc đó chắc phòng hồ sơ đã thay rèm cửa.

## Mẩu nhỏ còn lại

Alice nhìn cột cuối. Cột này không về 0. Cột này lại rất vội, chạy đến 0,1544 rồi ở yên đó. Con số lạ lùng ấy từ đâu ra?

Có hai mẩu thừa góp lại thành nó. Hôm trước ta đã so tổng $1+\frac12+\dots+\frac1x$ với diện tích dưới đường cong $1/t$. Các bậc thang nhô lên khỏi đường cong, và phần nhô lên là những mẩu nhỏ giống vây cá mập. Cộng tất cả lại thì được bao nhiêu? Hãy đẩy mọi mẩu sang trái, vào cùng một cột rộng 1. Mẩu thứ nhất nằm giữa hai độ cao 1 và $\frac12$, mẩu tiếp theo giữa $\frac12$ và $\frac13$, mẩu nữa giữa $\frac13$ và $\frac14$. Các mẩu nằm trên dưới nhau, không mẩu nào đè lên mẩu nào. Vậy có bao nhiêu mẩu đi nữa thì cũng nằm vừa trong một hình vuông cạnh 1.

![Hình 3. Bên trái là các mẩu giữa bậc thang và đường cong. Bên phải, các mẩu được đẩy vào một hình vuông, và không mẩu nào chạm vào chỗ của mẩu nào.](figs/03-vi.svg)

Vì thế mẩu thừa này không thể lớn mãi. Nó dừng ở một con số gọi là **hằng số Euler**, viết bằng chữ gamma của Hy Lạp: $\gamma=0{,}5772\dots$. Con số này hơn nửa hình vuông một chút, vì đường cong võng xuống, và mẩu nào cũng béo hơn hình tam giác một chút.

Mẩu thừa thứ hai là phần bị hụt khi ta quên các số dư. Với một trăm trang, mỗi trang hụt 0,37, với một nghìn trang là 0,42, còn về lâu về dài là $1-\gamma=0{,}4228\dots$. Lấy phần được ở các bậc thang trừ phần hụt ở các số dư:

$$\gamma-(1-\gamma)=2\gamma-1=0{,}1544\dots$$

Vậy là Oliver có một quy tắc tốt hơn cho ông hàng trà: tính đến ngày $x$, số trung bình là $\log x+0{,}1544$, và phần còn sai thì tiến về 0.

## Hàng rào hai bên

Vậy còn sai bao nhiêu? Giáo sư Abel có sẵn một cách viết cho những chuyện như thế, và từ sáng ông đã mong được đem ra dùng. Số khách của mọi ngày cộng lại, tính đến ngày $x$, là

$$D(x)=x\log x+(2\gamma-1)\,x+O(\sqrt x)$$

Chữ O lớn là một hàng rào. Chữ ấy nói rằng có một số cố định $C$, và sai số luôn ở giữa $-C\sqrt x$ và $C\sqrt x$. Hàng rào mỗi lúc một rộng theo $x$, nhưng rộng ra chậm thôi: đến ngày 10 000, căn chỉ là 100, còn số khách thì hơn chín mươi nghìn.

![Hình 4. Sai số của công thức tính đến ngày 1000. Mỗi ngày sai số nhảy một cái, nhưng vẫn ở giữa hai đường cong của hàng rào.](figs/04-vi.svg)

Oliver tận dụng ngay. Số 5 là $O(1)$, vì ở yên trong một hàng rào không bao giờ rộng ra. Số 7 cũng là $O(1)$. Vậy 5 là 7, và nhờ thế tiết kiệm được khối thìa cà phê. Nhưng dấu $=$ đứng trước chữ O không phải dấu bằng thật. Phải đọc là "là một trong những thứ ở yên trong hàng rào". Chỉ được đọc từ trái sang phải. Và hàng rào không cho biết con bò đang ở đâu. Có thể bò đứng sát rào, cũng có thể đứng ngay chính giữa.

## Vườn cây

Uống trà xong, cả ba ra vườn cây sau phòng hồ sơ. Cây trồng thành hàng thẳng, mỗi giao điểm của giấy kẻ ô một cây, và Alice đứng ở góc vườn. Cô thấy cây ở cột 3, hàng 2. Nhưng cô không thấy cây ở cột 6, hàng 4. Cây ấy nằm trên cùng một đường ngắm, xa gấp đôi, và bị cây đầu che mất. Cũng như thế, cây ở cột $a$, hàng $b$ bị che nếu cả hai số cùng chia hết cho một số lớn hơn 1. Vậy những cây nhìn thấy được chính là các cặp số lạ nhau.

![Hình 5. Vườn cây nhìn từ góc. Cây xanh thì nhìn thấy. Cây xám đứng sau một cây khác.](figs/05-vi.svg)

Trong ô vuông mười nhân mười, nhìn thấy 63 cây trong một trăm cây. Đến 100 là 60,87 phần trăm, đến 1000 là 60,84, đến 10 000 là 60,79. Lần này con số chịu dừng lại. Ở đâu, và vì sao?

Một cây bị số 2 che nếu cả cột lẫn hàng đều là số chẵn. Một nửa số cột và một nửa số hàng là chẵn, nên một phần tư số cây bị che, còn lại $1-\frac14$. Số 3 che một phần ba của một phần ba, tức một phần chín, và $1-\frac19$ số cây qua được. Hai chuyện ấy ghép với nhau ra sao? Hãy nhìn một khoảnh sáu cột sáu hàng. Trong 36 cây, số 2 che chín cây, số 3 che bốn cây, và có một cây, ở cột 6 hàng 6, nằm trong cả hai danh sách. Vậy còn lại $36-9-4+1=24$ cây. Đó đúng là $36\cdot\frac34\cdot\frac89$. Số 2 và số 3 không biết gì về nhau, nên các phần được nhân với nhau. Về lâu về dài, cứ thế mà đi qua mọi số nguyên tố.

| Sau các số nguyên tố | Phần còn lại |
|:---|---:|
| 2 | 0,7500 |
| 2, 3 | 0,6667 |
| 2, 3, 5 | 0,6400 |
| 2, 3, 5, 7 | 0,6269 |
| 2, 3, 5, 7, 11, 13 | 0,6181 |
| mọi số nguyên tố | 0,6079 |

Dòng cuối là $6/\pi^2$. Con số này đến từ một tổng nổi tiếng của Euler, và thật bất ngờ, vì có ai vẽ hình tròn nào trong vườn đâu. Muốn chứng minh thì còn phải kiểm tra xem vô số số nguyên tố hợp lại có làm hỏng cái mà từng số một vẫn để yên hay không. Nhân tiện, chính các con dấu của quầy thứ năm lo được việc ấy.

Vậy nếu bạn viết một phân số với tử và mẫu là hai số lớn chọn hú họa, thì có khoảng 61 phần trăm khả năng là phân số ấy không rút gọn được. Những ngọn đèn của quầy thứ ba cũng có trung bình của mình. Cấp trung bình của $\varphi(n)$ là $6n/\pi^2$, nên trong một vòng $n$ ngọn đèn, trung bình có khoảng 61 phần trăm đèn sáng. Còn từng ngày một thì ở đây cũng cứ lên lên xuống xuống.

## Con đường đã đi

![Hình 6. Từ chín chén trà đến vườn cây.](figs/06-vi.svg)

Từ nay Oliver hỏi lịch xem cần mấy cái chén. Tối nào cậu cũng phân tích số của ngày hôm sau ra thừa số rồi đếm ước, còn ông hàng trà thì được nhận lôgarit. Rửa xong sáu mươi cái chén, cậu nằm trên cỏ, thử đếm những cây bị che. Một phần tư bị số 2 che, một phần chín bị số 3 che. Cậu bớt cả hai, rồi ngồi bật dậy. Cây ở cột 6 hàng 6 đã bị bớt hai lần, y như chuỗi toàn hạt xanh. Thế còn cây bị ba số nguyên tố cùng che thì sao? Đúng lúc ấy, bà trưởng phòng bước qua cổng vườn, tay cầm một lá thư từ Thành phố Những Cây Cầu. Có người thư ký ở đó đã lấy 372 tấm thẻ ra khỏi một ngăn kéo chỉ có 360 tấm, và anh ta xin được giúp. Ai đã bớt quá tay, và ai sẽ sửa lại?

## Bí mật toán học

> **Giới hạn của các trung bình.** Khi $x\to\infty$,
>
> $$\frac{1}{x\log x}\sum_{n\le x}\tau(n)\to1,\qquad\frac1{x^2}\sum_{n\le x}\varphi(n)\to\frac3{\pi^2}.$$
>
> Tỉ lệ các cặp $(a,b)$ với $1\le a,b\le N$ và $\gcd(a,b)=1$ tiến đến $\frac6{\pi^2}=0{,}6079\dots$ khi $N\to\infty$.
>
> **Hằng số Euler.** $\gamma=\lim_{n\to\infty}\left(1+\frac12+\dots+\frac1n-\log n\right)=0{,}5772\dots$
>
> **Số hạng thứ hai.** $\lim_{x\to\infty}\left(\frac1x\sum_{n\le x}\tau(n)-\log x\right)=2\gamma-1$.
>
> **Hàng rào.** $f(x)=O(g(x))$ nghĩa là: có một số $C$ sao cho $|f(x)|\le C\,g(x)$ với mọi $x\ge1$.

Cách đọc: $\to$ đọc là "tiến đến", còn $x\to\infty$ đọc là "$x$ tiến ra vô cực", tức là $x$ tăng vượt mọi mức. $\infty$ không phải là một ngày mà ta có thể đi tới. Số $C$ trong hàng rào không được thay đổi theo $x$. Viết theo lối này, định lý của câu chuyện trước là $D(x)=x\log x+O(x)$, còn tờ giấy gập đôi cho kết quả chính xác hơn, $D(x)=x\log x+(2\gamma-1)x+O(\sqrt x)$. Ký hiệu $\gcd(a,b)$ là ước chung lớn nhất, nên $\gcd(a,b)=1$ nghĩa là $a$ và $b$ lạ nhau. Tỉ lệ $\frac3{\pi^2}$ của $\varphi$ bằng một nửa của $\frac6{\pi^2}$, vì các ngọn đèn đến $N$ chỉ chiếm một nửa hình vuông.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cấp trung bình | Chín cái chén, hai người khách, sáu mươi người khách | Nói về nhiều ngày, không nói về một ngày |
| Giới hạn | Trò chơi với mức chênh cho phép | Nói cho chính xác "về lâu về dài" là gì |
| Hằng số Euler $\gamma$ | Vây cá mập trong một hình vuông | Biết rõ tổng $1+\frac12+\dots+\frac1n$ |
| $O(\sqrt x)$ | Hàng rào hai bên | Nói xem được phép sai bao nhiêu |
| $6/\pi^2$ | Những cái cây nhìn từ góc vườn | Khả năng hai số lạ nhau |

## Thử nghĩ xem

1. Ngày 5042 có bao nhiêu người khách, và đó là những ai? Những ngày nào thì có một số lẻ người khách?
2. Có đúng là $x=O(x^2)$ với $x\ge1$ không? Còn $x^2=O(x)$?
3. Một vườn cây có 10 000 cột và 10 000 hàng. Đứng ở góc vườn thì nhìn thấy khoảng bao nhiêu cây?

::: {.answers}
**Lời giải.** 1. $5042=2\cdot2521$, và 2521 là số nguyên tố. Vậy 1, 2, 2521 và 5042 đến, bốn người khách. Số khách lẻ vào những ngày là số chính phương, chẳng hạn $5041=71^2$ có ba người khách, cũng như trên nếp gập của tờ giấy. 2. Đúng, với $C=1$, vì $x\le x^2$ khi $x\ge1$. Còn điều sau thì không: từ $x^2\le C\,x$ suy ra $x\le C$, mà $x$ tăng vượt mọi số $C$. 3. Khoảng $0{,}6079\cdot100\,000\,000$, tức gần 61 triệu cây. Con số chính xác là 60 794 971.
:::

## Ghi chú lịch sử

**Con số mà chưa ai biết rõ.** Năm 1740, Euler mô tả hằng số $\gamma$ và cho rằng con số này "đáng được xem xét nghiêm túc". Muốn tính bao nhiêu chữ số cũng được. Nhưng $\gamma$ có phải là phân số của hai số nguyên hay không thì chưa ai biết, và đến năm 2026 vẫn vậy. Hilbert kể đây là một câu hỏi mà các nhà toán học đành đứng bó tay. Người ta đồn rằng nhà toán học Anh Hardy từng hứa nhường ghế giáo sư của mình ở Oxford cho ai chứng minh được đó không phải là phân số, nhưng chưa ai tìm thấy ông viết điều ấy ở đâu. Vậy là trong tổng số khách của mọi ngày có một mẩu mà ta nhìn rõ đến hàng nghìn chữ số, nhưng vẫn không biết đó là số gì.

*Nguồn: MathWorld, E. W. Weisstein, "Euler-Mascheroni Constant".*

**Trò may rủi.** Các con số đã cố định từ muôn đời, vậy có được phép nói đến may rủi không? Mark Kac cho là được. Cùng với Paul Erdős, ông đưa các phương pháp xác suất vào lý thuyết số, và về sau ông kể rằng đó là việc khiến ông vui nhất. "Nói cho có chất thơ," ông bảo, "thì các số nguyên tố chơi trò may rủi." Ta cũng đã chơi trò ấy trong vườn cây, khi để số 2 và số 3 che cây như thể hai số ấy chẳng biết gì về nhau.

*Nguồn: MacTutor History of Mathematics, J. J. O'Connor và E. F. Robertson, "Mark Kac".*
